> Using Beckham_regime

# Tests de frontera — `Beckham_regime` (W1-19: art. 93 LIRPF y arts. 113 a 120 RIRPF)

Cubre la opción y sus condiciones del art. 93.1 LIRPF con las condiciones reglamentarias del
art. 113.1 y 113.2 RIRPF, la duración del art. 115 y los arts. 116 a 118 RIRPF; la extensión al
cónyuge y a los hijos del art. 93.3 LIRPF y del art. 113.3 RIRPF; la deuda tributaria del
art. 93.2 LIRPF y del art. 114.1 y 114.2 RIRPF; y la retención sobre rendimientos del trabajo de los
arts. 93.2.f) LIRPF y 114.3 RIRPF.

Umbrales y fronteras probados:

| Umbral | Artículo | Tests |
| :--- | :--- | :--- |
| `$0` | arts. 93.1.b).4.º, 93.2.e) y 93.2.f) | sin remuneración, sin rentas, base y retención nulas |
| `$600,000.00` | arts. 93.2.e).1.º, 114.2.b) b') y 114.3 | escala del resto de rentas, límite de la deducción y retención del trabajo |
| `$6,000.00`, `$50,000.00`, `$200,000.00` y `$300,000.00` | art. 93.2.e).2.º | tabla del ahorro |
| `40 %` | art. 93.1.b).4.º | remuneración frente a la totalidad de los rendimientos |
| `183` días | art. 115.2 RIRPF | permanencia en territorio español |
| `6` meses | art. 116.1 RIRPF | plazo de la opción, con el último día del mes |
| `5` períodos | arts. 93.1 LIRPF y 115 RIRPF | duración del régimen |

Los dos umbrales del backlog del ticket (`$0` y `$600,000.00`) coinciden con el texto fijado. El
texto fija además los cuatro límites de la tabla del ahorro, el 40 por ciento de la letra b).4.º, los
183 días del art. 115.2 RIRPF, los seis meses del art. 116.1 RIRPF y los cinco períodos siguientes al
del cambio de residencia, que se prueban aquí.

En los importes con céntimos cada umbral `u` se prueba en `u - $0.01`, `u` y `u + $0.01`. Como el
art. 93.2.e).1.º aplica un tipo del 24 por ciento, el incremento de un céntimo por encima del umbral
produce `$0.00` de cuota adicional (`src/core/fiscal_math.catala_en.md` §4), y por eso los tres
casos del límite dan la misma cuota que la columna del BOE: se añade `$600,001.00` para mostrar dónde
se mueve la escala. En `u = $0` no se evalúa `u - $0.01`, porque ni la base liquidable ni la
remuneración pueden ser negativas. El 40 por ciento se compara en `decimal`, así que sus tres casos
—`$399.99`, `$400.00` y `$400.01` sobre `$1,000.00`— sí discriminan.

## 1. `BeckhamEligibility` — arts. 93.1 LIRPF, 113.1 y 113.2, 115 a 118 RIRPF

```catala
#[test]
declaration scope Test_Beckham_Eligibility_Employment_Displacement:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Employment_Displacement:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true
  assertion result.regime_applies_in_tax_period = true
  assertion result.presence_rule_art_115_2_met = true

#[test]
declaration scope Test_Beckham_Eligibility_Without_Fiscal_Residence:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Without_Fiscal_Residence:
  definition result.acquires_fiscal_residence_in_spain equals false
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Displacement_Outside_Application_Window:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Displacement_Outside_Application_Window:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals false
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_No_Displacement_Circumstance:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_No_Displacement_Circumstance:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false
  assertion result.regime_applies_in_tax_period = false

#[test]
declaration scope Test_Beckham_Eligibility_Prior_Residence_Five_Periods:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Prior_Residence_Five_Periods:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals true
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false
  assertion result.regime_applies_in_tax_period = false

#[test]
declaration scope Test_Beckham_Eligibility_Professional_Athlete_Relation:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Professional_Athlete_Relation:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals true
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Athlete_Relation_And_Administrator:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Athlete_Relation_And_Administrator:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals true
  definition result.entity_administrator_displacement equals true
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Patrimonial_Entity_Related_Participation:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Patrimonial_Entity_Related_Participation:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals true
  definition result.patrimonial_entity_related_participation equals true
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Entrepreneurial_Activity:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Entrepreneurial_Activity:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals true
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Remuneration_399_99:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Remuneration_399_99:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals true
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $399.99
  definition result.total_business_professional_and_employment_income equals $1,000.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Remuneration_400_00:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Remuneration_400_00:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals true
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $400.00
  definition result.total_business_professional_and_employment_income equals $1,000.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Remuneration_400_01:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Remuneration_400_01:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals true
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $400.01
  definition result.total_business_professional_and_employment_income equals $1,000.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Remuneration_Zero:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Remuneration_Zero:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals true
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Research_Activity_400_01:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Research_Activity_400_01:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals true
  definition result.activity_remuneration equals $400.01
  definition result.total_business_professional_and_employment_income equals $1,000.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Permanent_Establishment:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Permanent_Establishment:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals true
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Permanent_Establishment_Entrepreneurial_Activity:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Permanent_Establishment_Entrepreneurial_Activity:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals true
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals true
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Permanent_Establishment_Remuneration_400_01:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Permanent_Establishment_Remuneration_400_01:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals true
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $400.01
  definition result.total_business_professional_and_employment_income equals $1,000.00
  definition result.permanent_establishment_income equals true
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Permanent_Establishment_Remuneration_400_00:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Permanent_Establishment_Remuneration_400_00:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals false
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals true
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $400.00
  definition result.total_business_professional_and_employment_income equals $1,000.00
  definition result.permanent_establishment_income equals true
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Art_89_B_Special_Procedure:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Art_89_B_Special_Procedure:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals true
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Previous_Renunciation:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Previous_Renunciation:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals true
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Art_89_B_And_Previous_Renunciation:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Art_89_B_And_Previous_Renunciation:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals true
  definition result.previously_renounced_or_excluded equals true
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Option_Deadline_Last_Day:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Option_Deadline_Last_Day:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-08-31|
  definition result.option_communication_date equals |2027-02-28|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true

#[test]
declaration scope Test_Beckham_Eligibility_Option_After_Deadline:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Option_After_Deadline:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-08-31|
  definition result.option_communication_date equals |2027-03-01|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = false

#[test]
declaration scope Test_Beckham_Eligibility_Option_Not_Exercised:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Option_Not_Exercised:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals false
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.regime_option_available = true
  assertion result.regime_applies_in_tax_period = false

#[test]
declaration scope Test_Beckham_Eligibility_Fifth_Following_Period:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Fifth_Following_Period:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 5
  assertion result.regime_applies_in_tax_period = true

#[test]
declaration scope Test_Beckham_Eligibility_Sixth_Period:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Sixth_Period:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 200
  definition result.periods_elapsed_since_residence_acquisition equals 6
  assertion result.regime_option_available = true
  assertion result.regime_applies_in_tax_period = false

#[test]
declaration scope Test_Beckham_Eligibility_Presence_182_Days:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Presence_182_Days:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 182
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.presence_rule_art_115_2_met = false
  assertion result.regime_applies_in_tax_period = true

#[test]
declaration scope Test_Beckham_Eligibility_Presence_183_Days:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Presence_183_Days:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 183
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.presence_rule_art_115_2_met = false

#[test]
declaration scope Test_Beckham_Eligibility_Presence_184_Days:
  output result scope Beckham_regime.BeckhamEligibility

scope Test_Beckham_Eligibility_Presence_184_Days:
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.displacement_in_application_year_or_previous equals true
  definition result.employment_relationship_displacement equals true
  definition result.professional_athlete_special_relationship equals false
  definition result.entity_administrator_displacement equals false
  definition result.patrimonial_entity_related_participation equals false
  definition result.entrepreneurial_activity_with_favourable_report equals false
  definition result.highly_qualified_professional equals false
  definition result.training_research_development_innovation_activity equals false
  definition result.activity_remuneration equals $0.00
  definition result.total_business_professional_and_employment_income equals $0.00
  definition result.permanent_establishment_income equals false
  definition result.art_89_b_special_procedure_applied equals false
  definition result.previously_renounced_or_excluded equals false
  definition result.activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.days_of_presence_in_spain_after_displacement equals 184
  definition result.periods_elapsed_since_residence_acquisition equals 0
  assertion result.presence_rule_art_115_2_met = true

```

## 2. `BeckhamFamilyMemberEligibility` — arts. 93.3 LIRPF, 113.3, 116.1.b) y 118.4 RIRPF

```catala
#[test]
declaration scope Test_Beckham_Family_Spouse_With_Taxpayer:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Spouse_With_Taxpayer:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Child_24_Years:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Child_24_Years:
  definition result.relationship equals Child
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |2002-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Child_25_Years:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Child_25_Years:
  definition result.relationship equals Child
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |2001-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Child_25_Years_With_Disability:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Child_25_Years_With_Disability:
  definition result.relationship equals Child
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |2001-06-15|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals true
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Child_40_Years_With_Disability:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Child_40_Years_With_Disability:
  definition result.relationship equals Child
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1986-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals true
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Child_Birthday_Reached:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Child_Birthday_Reached:
  definition result.relationship equals Child
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |2001-12-31|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Child_Birthday_Not_Reached:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Child_Birthday_Not_Reached:
  definition result.relationship equals Child
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |2002-01-01|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Parent_Without_Marriage_Bond:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Parent_Without_Marriage_Bond:
  definition result.relationship equals ParentWithoutMarriageBond
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Displaced_Before_Taxpayer:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Displaced_Before_Taxpayer:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals BeforeTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Displaced_Before_With_Prior_Residence:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Displaced_Before_With_Prior_Residence:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals BeforeTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals true
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Displaced_After_First_Period_Finished:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Displaced_After_First_Period_Finished:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals AfterTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals true
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Displaced_After_First_Period_Open:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Displaced_After_First_Period_Open:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals AfterTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Without_Fiscal_Residence:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Without_Fiscal_Residence:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals false
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Prior_Residence:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Prior_Residence:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals true
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Permanent_Establishment:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Permanent_Establishment:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals true
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Family_Bases_Equal:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Family_Bases_Equal:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $100,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Family_Bases_One_Cent_Below:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Family_Bases_One_Cent_Below:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $99,999.99
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Family_Bases_One_Cent_Above:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Family_Bases_One_Cent_Above:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $100,000.01
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Taxpayer_Regime_Ended:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Taxpayer_Regime_Ended:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals false
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Joint_Exclusion:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Joint_Exclusion:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals true
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Regime_Ended_And_Joint_Exclusion:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Regime_Ended_And_Joint_Exclusion:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals false
  definition result.joint_exclusion_triggered equals true
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Option_Not_Exercised:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Option_Not_Exercised:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals false
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Entry_Deadline_Greater_Last_Day:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Entry_Deadline_Greater_Last_Day:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-12-31|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2027-06-30|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = true

#[test]
declaration scope Test_Beckham_Family_Entry_Deadline_Greater_Exceeded:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Entry_Deadline_Greater_Exceeded:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-12-31|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2027-07-01|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $30,000.00
  definition result.taxpayer_taxable_base equals $100,000.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

#[test]
declaration scope Test_Beckham_Family_Zero_Taxable_Bases:
  output result scope Beckham_regime.BeckhamFamilyMemberEligibility

scope Test_Beckham_Family_Zero_Taxable_Bases:
  definition result.relationship equals Spouse
  definition result.displacement_timing equals WithTaxpayer
  definition result.acquires_fiscal_residence_in_spain equals true
  definition result.resident_in_spain_in_previous_five_tax_periods equals false
  definition result.permanent_establishment_income equals false
  definition result.birth_date equals |1990-05-20|
  definition result.accrual_date equals |2026-12-31|
  definition result.has_disability equals false
  definition result.spain_entry_date equals |2026-03-01|
  definition result.taxpayer_activity_start_date equals |2026-01-15|
  definition result.option_communication_date equals |2026-06-15|
  definition result.option_exercised equals true
  definition result.taxpayer_first_regime_period_finished equals false
  definition result.residence_acquired_before_taxpayer_regime_start equals false
  definition result.family_taxable_bases_sum equals $0.00
  definition result.taxpayer_taxable_base equals $0.00
  definition result.taxpayer_regime_applies_in_tax_period equals true
  definition result.joint_exclusion_triggered equals false
  assertion result.family_regime_applies = false

```

## 3. `BeckhamTaxLiability` — arts. 93.2 LIRPF y 114.1 y 114.2 RIRPF

```catala
#[test]
declaration scope Test_Beckham_Tax_Taxable_Base_Zero:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Taxable_Base_Zero:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.taxable_base = $0.00
  assertion result.other_income_gross_tax = $0.00
  assertion result.savings_income_gross_tax = $0.00
  assertion result.gross_tax = $0.00
  assertion result.international_double_taxation_deduction = $0.00
  assertion result.final_tax_due = $0.00

#[test]
declaration scope Test_Beckham_Tax_Other_Income_599_999_99:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Other_Income_599_999_99:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $599,999.99
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.other_income_gross_tax = $144,000.00
  assertion result.gross_tax = $144,000.00

#[test]
declaration scope Test_Beckham_Tax_Other_Income_600_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Other_Income_600_000_00:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $600,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.taxable_base = $600,000.00
  assertion result.other_income_gross_tax = $144,000.00

#[test]
declaration scope Test_Beckham_Tax_Other_Income_600_000_01:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Other_Income_600_000_01:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $600,000.01
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.other_income_gross_tax = $144,000.00

#[test]
declaration scope Test_Beckham_Tax_Other_Income_600_001_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Other_Income_600_001_00:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $600,001.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.other_income_gross_tax = $144,000.47

#[test]
declaration scope Test_Beckham_Tax_Other_Income_1_000_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Other_Income_1_000_000_00:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $1,000,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.other_income_gross_tax = $332,000.00

#[test]
declaration scope Test_Beckham_Tax_Savings_0_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_0_00:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $0.00

#[test]
declaration scope Test_Beckham_Tax_Savings_5_999_99:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_5_999_99:
  definition result.savings_income_art_25_1_f equals $5,999.99
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $1,140.00

#[test]
declaration scope Test_Beckham_Tax_Savings_6_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_6_000_00:
  definition result.savings_income_art_25_1_f equals $6,000.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $1,140.00

#[test]
declaration scope Test_Beckham_Tax_Savings_6_000_01:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_6_000_01:
  definition result.savings_income_art_25_1_f equals $6,000.01
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $1,140.00

#[test]
declaration scope Test_Beckham_Tax_Savings_6_001_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_6_001_00:
  definition result.savings_income_art_25_1_f equals $6,001.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $1,140.21

#[test]
declaration scope Test_Beckham_Tax_Savings_49_999_99:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_49_999_99:
  definition result.savings_income_art_25_1_f equals $49,999.99
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $10,380.00

#[test]
declaration scope Test_Beckham_Tax_Savings_50_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_50_000_00:
  definition result.savings_income_art_25_1_f equals $50,000.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $10,380.00

#[test]
declaration scope Test_Beckham_Tax_Savings_50_000_01:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_50_000_01:
  definition result.savings_income_art_25_1_f equals $50,000.01
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $10,380.00

#[test]
declaration scope Test_Beckham_Tax_Savings_199_999_99:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_199_999_99:
  definition result.savings_income_art_25_1_f equals $199,999.99
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $44,880.00

#[test]
declaration scope Test_Beckham_Tax_Savings_200_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_200_000_00:
  definition result.savings_income_art_25_1_f equals $200,000.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $44,880.00

#[test]
declaration scope Test_Beckham_Tax_Savings_200_000_01:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_200_000_01:
  definition result.savings_income_art_25_1_f equals $200,000.01
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $44,880.00

#[test]
declaration scope Test_Beckham_Tax_Savings_300_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_300_000_00:
  definition result.savings_income_art_25_1_f equals $300,000.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $71,880.00

#[test]
declaration scope Test_Beckham_Tax_Savings_300_000_01:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_300_000_01:
  definition result.savings_income_art_25_1_f equals $300,000.01
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $71,880.00

#[test]
declaration scope Test_Beckham_Tax_Savings_400_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Savings_400_000_00:
  definition result.savings_income_art_25_1_f equals $400,000.00
  definition result.other_income equals $0.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $0.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.savings_income_gross_tax = $101,880.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_Without_Foreign_Income:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_Without_Foreign_Income:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $0.00
  definition result.foreign_tax_paid_on_that_income equals $5,000.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.double_taxation_deduction_limit = $0.00
  assertion result.international_double_taxation_deduction = $0.00
  assertion result.final_tax_due = $24,000.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_Cap_Binding:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_Cap_Binding:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $50,000.00
  definition result.foreign_tax_paid_on_that_income equals $20,000.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.gross_tax = $24,000.00
  assertion result.double_taxation_deduction_limit = $3,600.00
  assertion result.international_double_taxation_deduction = $3,600.00
  assertion result.final_tax_due = $20,400.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_Cap_Not_Binding:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_Cap_Not_Binding:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $50,000.00
  definition result.foreign_tax_paid_on_that_income equals $2,000.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.international_double_taxation_deduction = $2,000.00
  assertion result.final_tax_due = $22,000.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_Equal_To_Cap:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_Equal_To_Cap:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $50,000.00
  definition result.foreign_tax_paid_on_that_income equals $3,600.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.international_double_taxation_deduction = $3,600.00
  assertion result.final_tax_due = $20,400.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_One_Cent_Below_Cap:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_One_Cent_Below_Cap:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $50,000.00
  definition result.foreign_tax_paid_on_that_income equals $3,599.99
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.international_double_taxation_deduction = $3,599.99
  assertion result.final_tax_due = $20,400.01

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_Savings_Part_Excluded_From_Rate:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_Savings_Part_Excluded_From_Rate:
  definition result.savings_income_art_25_1_f equals $200,000.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $50,000.00
  definition result.foreign_tax_paid_on_that_income equals $20,000.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.taxable_base = $300,000.00
  assertion result.gross_tax = $68,880.00
  assertion result.international_double_taxation_deduction = $3,600.00
  assertion result.final_tax_due = $65,280.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_With_Art_26_Deductions:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_With_Art_26_Deductions:
  definition result.savings_income_art_25_1_f equals $200,000.00
  definition result.other_income equals $100,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $50,000.00
  definition result.foreign_tax_paid_on_that_income equals $20,000.00
  definition result.deductions_against_gross_tax_art_26 equals $1,500.00
  assertion result.final_tax_due = $63,780.00

#[test]
declaration scope Test_Beckham_Tax_Double_Taxation_At_600_000_00:
  output result scope Beckham_regime.BeckhamTaxLiability

scope Test_Beckham_Tax_Double_Taxation_At_600_000_00:
  definition result.savings_income_art_25_1_f equals $0.00
  definition result.other_income equals $600,000.00
  definition result.foreign_employment_and_entrepreneurial_income equals $600,000.00
  definition result.foreign_tax_paid_on_that_income equals $100,000.00
  definition result.deductions_against_gross_tax_art_26 equals $0.00
  assertion result.gross_tax = $144,000.00
  assertion result.double_taxation_deduction_limit = $43,200.00
  assertion result.international_double_taxation_deduction = $43,200.00
  assertion result.final_tax_due = $100,800.00

```

## 4. `BeckhamEmploymentWithholding` — arts. 93.2.f) LIRPF y 114.3 RIRPF

```catala
#[test]
declaration scope Test_Beckham_Withholding_Withholding_Zero:
  output result scope Beckham_regime.BeckhamEmploymentWithholding

scope Test_Beckham_Withholding_Withholding_Zero:
  definition result.employment_remunerations_from_single_payer equals $0.00
  assertion result.ordinary_withholding_rate = 0.24
  assertion result.excess_withholding_rate = 0.47
  assertion result.excess_remunerations_threshold = $600,000.00
  assertion result.employment_withholding_amount = $0.00

#[test]
declaration scope Test_Beckham_Withholding_Withholding_599_999_99:
  output result scope Beckham_regime.BeckhamEmploymentWithholding

scope Test_Beckham_Withholding_Withholding_599_999_99:
  definition result.employment_remunerations_from_single_payer equals $599,999.99
  assertion result.employment_withholding_amount = $144,000.00

#[test]
declaration scope Test_Beckham_Withholding_Withholding_600_000_00:
  output result scope Beckham_regime.BeckhamEmploymentWithholding

scope Test_Beckham_Withholding_Withholding_600_000_00:
  definition result.employment_remunerations_from_single_payer equals $600,000.00
  assertion result.employment_withholding_amount = $144,000.00

#[test]
declaration scope Test_Beckham_Withholding_Withholding_600_000_01:
  output result scope Beckham_regime.BeckhamEmploymentWithholding

scope Test_Beckham_Withholding_Withholding_600_000_01:
  definition result.employment_remunerations_from_single_payer equals $600,000.01
  assertion result.employment_withholding_amount = $144,000.00

#[test]
declaration scope Test_Beckham_Withholding_Withholding_600_001_00:
  output result scope Beckham_regime.BeckhamEmploymentWithholding

scope Test_Beckham_Withholding_Withholding_600_001_00:
  definition result.employment_remunerations_from_single_payer equals $600,001.00
  assertion result.employment_withholding_amount = $144,000.47

#[test]
declaration scope Test_Beckham_Withholding_Withholding_1_000_000_00:
  output result scope Beckham_regime.BeckhamEmploymentWithholding

scope Test_Beckham_Withholding_Withholding_1_000_000_00:
  definition result.employment_remunerations_from_single_payer equals $1,000,000.00
  assertion result.employment_withholding_amount = $332,000.00

```
