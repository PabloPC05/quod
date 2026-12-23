> Using Employment_gross_2025

# Oracle ciego 2025: arts. 18 y 42.3 LIRPF

Casos calculados desde `sources/lirpf_35_2006/2025/BOE-A-2006-20764.md`. La reducción del art. 18.2
es el 30 % de la base elegible, con tope de 300.000 euros; el art. 42.3.e) exime seguro médico
hasta 500 euros por persona y 1.500 por persona con discapacidad, y las letras a) y b) regulan
comedor y transporte colectivo. Los resultados son cálculos legales independientes.

```catala
#[test]
declaration scope EmploymentGrossOracle_2025:
  output result scope Employment_gross_2025.GrossEmploymentIncome2025

scope EmploymentGrossOracle_2025:
  definition result.monetary_compensations equals $10,000.00
  definition result.taxable_travel_and_subsistence_allowances equals $500.00
  definition result.reclassified_as_business_income equals false
  definition result.in_kind_income equals $250.00
  assertion result.gross_employment_income = $10,750.00
```

```catala
#[test]
declaration scope IrregularReductionZeroOracle_2025:
  output result scope Employment_gross_2025.IrregularWorkReduction2025

scope IrregularReductionZeroOracle_2025:
  definition result.gross_amount equals $0.00
  definition result.generation_period_over_two_years equals true
  definition result.notoriously_irregular_in_time equals false
  definition result.imputed_in_single_tax_period equals true
  definition result.paid_as_income_stream equals false
  definition result.article_17_2_a_benefit equals false
  definition result.reduction_applied_in_previous_five_tax_periods equals false
  definition result.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition result.is_article_17_2_a_1_or_2_benefit equals false
  definition result.received_in_capital_form equals false
  definition result.more_than_two_years_since_first_contribution equals false
  definition result.invalidity_benefit equals false
  definition result.employer_contributions_imputed_reducing_tax_base equals false
  assertion result.irregular_work_reduction = $0.00
```

```catala
#[test]
declaration scope IrregularReductionCapMinusCentOracle_2025:
  output result scope Employment_gross_2025.IrregularWorkReduction2025

scope IrregularReductionCapMinusCentOracle_2025:
  definition result.gross_amount equals $299,999.99
  definition result.generation_period_over_two_years equals true
  definition result.notoriously_irregular_in_time equals false
  definition result.imputed_in_single_tax_period equals true
  definition result.paid_as_income_stream equals false
  definition result.article_17_2_a_benefit equals false
  definition result.reduction_applied_in_previous_five_tax_periods equals false
  definition result.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition result.is_article_17_2_a_1_or_2_benefit equals false
  definition result.received_in_capital_form equals false
  definition result.more_than_two_years_since_first_contribution equals false
  definition result.invalidity_benefit equals false
  definition result.employer_contributions_imputed_reducing_tax_base equals false
  assertion result.irregular_work_reduction = $90,000.00
```

```catala
#[test]
declaration scope IrregularReductionAtCapOracle_2025:
  output result scope Employment_gross_2025.IrregularWorkReduction2025

scope IrregularReductionAtCapOracle_2025:
  definition result.gross_amount equals $300,000.00
  definition result.generation_period_over_two_years equals true
  definition result.notoriously_irregular_in_time equals false
  definition result.imputed_in_single_tax_period equals true
  definition result.paid_as_income_stream equals false
  definition result.article_17_2_a_benefit equals false
  definition result.reduction_applied_in_previous_five_tax_periods equals false
  definition result.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition result.is_article_17_2_a_1_or_2_benefit equals false
  definition result.received_in_capital_form equals false
  definition result.more_than_two_years_since_first_contribution equals false
  definition result.invalidity_benefit equals false
  definition result.employer_contributions_imputed_reducing_tax_base equals false
  assertion result.irregular_work_reduction = $90,000.00
```

```catala
#[test]
declaration scope IrregularReductionCapPlusCentOracle_2025:
  output result scope Employment_gross_2025.IrregularWorkReduction2025

scope IrregularReductionCapPlusCentOracle_2025:
  definition result.gross_amount equals $300,000.01
  definition result.generation_period_over_two_years equals true
  definition result.notoriously_irregular_in_time equals false
  definition result.imputed_in_single_tax_period equals true
  definition result.paid_as_income_stream equals false
  definition result.article_17_2_a_benefit equals false
  definition result.reduction_applied_in_previous_five_tax_periods equals false
  definition result.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition result.is_article_17_2_a_1_or_2_benefit equals false
  definition result.received_in_capital_form equals false
  definition result.more_than_two_years_since_first_contribution equals false
  definition result.invalidity_benefit equals false
  definition result.employer_contributions_imputed_reducing_tax_base equals false
  assertion result.irregular_work_reduction = $90,000.00
```

```catala
#[test]
declaration scope IrregularReductionNotSinglePeriodOracle_2025:
  output result scope Employment_gross_2025.IrregularWorkReduction2025

scope IrregularReductionNotSinglePeriodOracle_2025:
  definition result.gross_amount equals $100,000.00
  definition result.generation_period_over_two_years equals true
  definition result.notoriously_irregular_in_time equals false
  definition result.imputed_in_single_tax_period equals false
  definition result.paid_as_income_stream equals true
  definition result.article_17_2_a_benefit equals false
  definition result.reduction_applied_in_previous_five_tax_periods equals false
  definition result.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition result.is_article_17_2_a_1_or_2_benefit equals false
  definition result.received_in_capital_form equals false
  definition result.more_than_two_years_since_first_contribution equals false
  definition result.invalidity_benefit equals false
  definition result.employer_contributions_imputed_reducing_tax_base equals false
  assertion result.irregular_work_reduction = $0.00
```

```catala
#[test]
declaration scope MedicalInsuranceExemptionOracle_2025:
  output result scope Employment_gross_2025.InKindValuation2025

scope MedicalInsuranceExemptionOracle_2025:
  definition result.income_class equals Employment_gross_2025.InKindEmploymentIncomeClass2025.HealthInsurance
  definition result.amount_satisfied_by_payer equals $3,000.00
  definition result.payer_is_usual_provider equals false
  definition result.public_offer_price equals $0.00
  definition result.catastral_value equals $0.00
  definition result.catastral_value_available equals false
  definition result.catastral_value_revised_last_ten_years equals false
  definition result.administration_checked_value equals $0.00
  definition result.acquisition_value equals $0.00
  definition result.remaining_employment_compensations equals $0.00
  definition result.vehicle_acquisition_cost equals $0.00
  definition result.vehicle_owned_by_payer equals false
  definition result.vehicle_market_value_as_new equals $0.00
  definition result.vehicle_valuation_reduction_rate equals 0.00
  definition result.interest_paid equals $0.00
  definition result.legal_interest_amount equals $0.00
  definition result.meal_allowance_days equals 0
  definition result.insured_persons equals 3
  definition result.insured_disabled_persons equals 1
  definition result.company_is_emerging_startup equals false
  definition result.offer_extended_to_all_employees equals false
  definition result.owns_over_five_percent_of_company equals false
  definition result.payer_delivers_cash_to_acquire_the_goods equals false
  definition result.withholding_on_account equals $0.00
  definition result.withholding_repercutido_to_recipient equals false
  assertion result.exempt_amount = $2,500.00
  assertion result.taxable_in_kind_income = $500.00
```

```catala
#[test]
declaration scope PublicTransportExemptionOracle_2025:
  output result scope Employment_gross_2025.InKindValuation2025

scope PublicTransportExemptionOracle_2025:
  definition result.income_class equals Employment_gross_2025.InKindEmploymentIncomeClass2025.PublicTransportCard
  definition result.amount_satisfied_by_payer equals $1,600.00
  definition result.payer_is_usual_provider equals false
  definition result.public_offer_price equals $0.00
  definition result.catastral_value equals $0.00
  definition result.catastral_value_available equals false
  definition result.catastral_value_revised_last_ten_years equals false
  definition result.administration_checked_value equals $0.00
  definition result.acquisition_value equals $0.00
  definition result.remaining_employment_compensations equals $0.00
  definition result.vehicle_acquisition_cost equals $0.00
  definition result.vehicle_owned_by_payer equals false
  definition result.vehicle_market_value_as_new equals $0.00
  definition result.vehicle_valuation_reduction_rate equals 0.00
  definition result.interest_paid equals $0.00
  definition result.legal_interest_amount equals $0.00
  definition result.meal_allowance_days equals 0
  definition result.insured_persons equals 0
  definition result.insured_disabled_persons equals 0
  definition result.company_is_emerging_startup equals false
  definition result.offer_extended_to_all_employees equals false
  definition result.owns_over_five_percent_of_company equals false
  definition result.payer_delivers_cash_to_acquire_the_goods equals false
  definition result.withholding_on_account equals $0.00
  definition result.withholding_repercutido_to_recipient equals false
  assertion result.exempt_amount = $1,500.00
  assertion result.taxable_in_kind_income = $100.00
```

```catala
#[test]
declaration scope MealVoucherExemptionOracle_2025:
  output result scope Employment_gross_2025.InKindValuation2025

scope MealVoucherExemptionOracle_2025:
  definition result.income_class equals Employment_gross_2025.InKindEmploymentIncomeClass2025.CompanyCanteen
  definition result.amount_satisfied_by_payer equals $220.00
  definition result.payer_is_usual_provider equals false
  definition result.public_offer_price equals $0.00
  definition result.catastral_value equals $0.00
  definition result.catastral_value_available equals false
  definition result.catastral_value_revised_last_ten_years equals false
  definition result.administration_checked_value equals $0.00
  definition result.acquisition_value equals $0.00
  definition result.remaining_employment_compensations equals $0.00
  definition result.vehicle_acquisition_cost equals $0.00
  definition result.vehicle_owned_by_payer equals false
  definition result.vehicle_market_value_as_new equals $0.00
  definition result.vehicle_valuation_reduction_rate equals 0.00
  definition result.interest_paid equals $0.00
  definition result.legal_interest_amount equals $0.00
  definition result.meal_allowance_days equals 20
  definition result.insured_persons equals 0
  definition result.insured_disabled_persons equals 0
  definition result.company_is_emerging_startup equals false
  definition result.offer_extended_to_all_employees equals false
  definition result.owns_over_five_percent_of_company equals false
  definition result.payer_delivers_cash_to_acquire_the_goods equals false
  definition result.withholding_on_account equals $0.00
  definition result.withholding_repercutido_to_recipient equals false
  assertion result.exempt_amount = $220.00
  assertion result.taxable_in_kind_income = $0.00
```
