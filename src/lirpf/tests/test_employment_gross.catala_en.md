> Using Employment_gross

# Tests W1-02 — Rendimientos íntegros del trabajo, irregulares y retribuciones en especie

Fronteras de los umbrales que el texto fijado impone a los tres *scopes*: 0, 300.000, 700.000 y 1.000.000 de euros del art. 18 LIRPF (con los cuatro puntos 0, u-0,01, u y u+0,01 en cada uno) y los límites del art. 42.3 LIRPF y de los arts. 43, 45 y 46 RIRPF (11, 500, 1.500, 12.000 y 50.000 euros).

## 1. Rendimiento íntegro del trabajo (art. 17 LIRPF)

```catala
#[test]
declaration scope Test_Gross_Monetary_Compensations:
  output result scope Employment_gross.GrossEmploymentIncome

#[test]
declaration scope Test_Gross_Monetary_Plus_In_Kind_Income:
  output result scope Employment_gross.GrossEmploymentIncome

#[test]
declaration scope Test_Gross_Reclassified_As_Business_Income_Art_17_3:
  output result scope Employment_gross.GrossEmploymentIncome
```

```catala
scope Test_Gross_Monetary_Compensations:
  definition result.monetary_compensations equals $30,000
  definition result.taxable_travel_and_subsistence_allowances equals $500
  definition result.in_kind_income equals $0
  definition result.reclassified_as_business_income equals false
  assertion result.gross_employment_income = $30,500

scope Test_Gross_Monetary_Plus_In_Kind_Income:
  definition result.monetary_compensations equals $40,000
  definition result.taxable_travel_and_subsistence_allowances equals $500
  definition result.in_kind_income equals $4,050
  definition result.reclassified_as_business_income equals false
  assertion result.gross_employment_income = $44,550

scope Test_Gross_Reclassified_As_Business_Income_Art_17_3:
  definition result.monetary_compensations equals $30,000
  definition result.taxable_travel_and_subsistence_allowances equals $0
  definition result.in_kind_income equals $0
  definition result.reclassified_as_business_income equals true
  assertion result.gross_employment_income = $0
```

## 2. Reducción por irregularidad (art. 18 LIRPF y art. 12 RIRPF)

```catala
#[test]
declaration scope Test_Irregular_Zero:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Zero_Plus_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Cap_300k_Less_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Cap_300k:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Cap_300k_Plus_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_700k_Less_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_700k:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_700k_Plus_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_800k_Mid_Band:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_1M_Less_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_1M:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Termination_1M_Plus_0_01:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Notoriously_Irregular_1M_Keeps_300k_Cap:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Notoriously_Irregular_2M_Keeps_300k_Cap:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Paid_As_Income_Stream:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Article_17_2_a_Benefit:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Reduction_Applied_In_Previous_Five_Years:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Notoriously_Irregular_After_Previous_Reduction:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Not_Imputed_In_Single_Period:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Irregular_Not_Qualified_As_Irregular:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Capital_Benefit_Without_300k_Cap:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Capital_Benefit_Invalidity_Without_Two_Years:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Capital_Benefit_Less_Than_Two_Years:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Capital_Benefit_Received_As_Income_Stream:
  output reduction scope Employment_gross.IrregularWorkReduction

#[test]
declaration scope Test_Employer_Contributions_Imputed_Excluded:
  output reduction scope Employment_gross.IrregularWorkReduction
```

```catala
scope Test_Irregular_Zero:
  definition reduction.gross_amount equals $0
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Irregular_Zero_Plus_0_01:
  definition reduction.gross_amount equals $0.01
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Irregular_Cap_300k_Less_0_01:
  definition reduction.gross_amount equals $299,999.99
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Irregular_Cap_300k:
  definition reduction.gross_amount equals $300,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Irregular_Cap_300k_Plus_0_01:
  definition reduction.gross_amount equals $300,000.01
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Termination_700k_Less_0_01:
  definition reduction.gross_amount equals $699,999.99
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Termination_700k:
  definition reduction.gross_amount equals $700,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Termination_700k_Plus_0_01:
  definition reduction.gross_amount equals $700,000.01
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Termination_800k_Mid_Band:
  definition reduction.gross_amount equals $800,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $60,000

scope Test_Termination_1M_Less_0_01:
  definition reduction.gross_amount equals $999,999.99
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Termination_1M:
  definition reduction.gross_amount equals $1,000,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Termination_1M_Plus_0_01:
  definition reduction.gross_amount equals $1,000,000.01
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals true
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Notoriously_Irregular_1M_Keeps_300k_Cap:
  definition reduction.gross_amount equals $1,000,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals true
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Notoriously_Irregular_2M_Keeps_300k_Cap:
  definition reduction.gross_amount equals $2,000,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals true
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $90,000

scope Test_Irregular_Paid_As_Income_Stream:
  definition reduction.gross_amount equals $100,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals true
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Irregular_Article_17_2_a_Benefit:
  definition reduction.gross_amount equals $100,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals true
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Irregular_Reduction_Applied_In_Previous_Five_Years:
  definition reduction.gross_amount equals $100,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals true
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Notoriously_Irregular_After_Previous_Reduction:
  definition reduction.gross_amount equals $50,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals true
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals true
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $15,000

scope Test_Irregular_Not_Imputed_In_Single_Period:
  definition reduction.gross_amount equals $100,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals false
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Irregular_Not_Qualified_As_Irregular:
  definition reduction.gross_amount equals $100,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Capital_Benefit_Without_300k_Cap:
  definition reduction.gross_amount equals $600,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals true
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals true
  definition reduction.received_in_capital_form equals true
  definition reduction.more_than_two_years_since_first_contribution equals true
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $180,000

scope Test_Capital_Benefit_Invalidity_Without_Two_Years:
  definition reduction.gross_amount equals $60,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals true
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals true
  definition reduction.received_in_capital_form equals true
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals true
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $18,000

scope Test_Capital_Benefit_Less_Than_Two_Years:
  definition reduction.gross_amount equals $60,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals true
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals true
  definition reduction.received_in_capital_form equals true
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Capital_Benefit_Received_As_Income_Stream:
  definition reduction.gross_amount equals $60,000
  definition reduction.generation_period_over_two_years equals false
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals true
  definition reduction.article_17_2_a_benefit equals true
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals true
  definition reduction.received_in_capital_form equals true
  definition reduction.more_than_two_years_since_first_contribution equals true
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals false
  assertion reduction.irregular_work_reduction = $0

scope Test_Employer_Contributions_Imputed_Excluded:
  definition reduction.gross_amount equals $100,000
  definition reduction.generation_period_over_two_years equals true
  definition reduction.notoriously_irregular_in_time equals false
  definition reduction.imputed_in_single_tax_period equals true
  definition reduction.paid_as_income_stream equals false
  definition reduction.article_17_2_a_benefit equals false
  definition reduction.reduction_applied_in_previous_five_tax_periods equals false
  definition reduction.derives_from_termination_of_employment_or_mercantile_relationship equals false
  definition reduction.is_article_17_2_a_1_or_2_benefit equals false
  definition reduction.received_in_capital_form equals false
  definition reduction.more_than_two_years_since_first_contribution equals false
  definition reduction.invalidity_benefit equals false
  definition reduction.employer_contributions_imputed_reducing_tax_base equals true
  assertion reduction.irregular_work_reduction = $0
```

## 3. Rentas en especie (arts. 42 y 43 LIRPF; arts. 43, 45, 46 y 48 RIRPF)

```catala
#[test]
declaration scope Test_InKind_Payer_Owned_Housing_Ten_Percent:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Payer_Owned_Housing_Capped_At_Ten_Percent_Of_Other_Compensations:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Payer_Owned_Housing_Revised_Catastral_Five_Percent:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Payer_Owned_Housing_Without_Catastral_Value:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Rented_Housing_Floor_Of_Payer_Owned_Rule:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Delivery_Acquisition_Cost:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Use_Twenty_Percent:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Use_Not_Owned_By_Payer:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Use_Thirty_Percent_Reduction:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Use_Reduction_Capped_At_Thirty_Percent:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Mixed_Use_AEAT_Example:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Without_Private_Use:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Vehicle_Mixed_Use_Single_Rounding:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Subsidised_Loan_Interest_Difference:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Payer_Cost:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Price_Offered_To_Public_Floor:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Price_Offered_Not_Applicable:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Withholding_On_Account_Added:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Withholding_Repercutido_Not_Added:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Cash_Delivered_Is_Monetary_Income:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Training_Is_Not_In_Kind_Income:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Accident_Insurance_Is_Not_In_Kind_Income:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Company_Canteen_Excess_Is_Taxable:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Company_Canteen_Limit_Less_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Company_Canteen_Limit:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Company_Canteen_Limit_Plus_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Limit_Less_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Limit:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Limit_Plus_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Two_Persons:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Disabled_Limit_Less_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Disabled_Limit:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Health_Insurance_Disabled_Limit_Plus_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Public_Transport_Limit_Less_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Public_Transport_Limit:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Public_Transport_Limit_Plus_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Limit_Less_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Limit:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Limit_Plus_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Emerging_Startup_Limit_Less_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Emerging_Startup_Limit:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Emerging_Startup_Limit_Plus_0_01:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Over_Five_Percent_Loses_Exemption:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Offer_Not_Extended_Loses_Exemption:
  output in_kind scope Employment_gross.InKindValuation

#[test]
declaration scope Test_InKind_Shares_Emerging_Startup_Without_Identical_Offer:
  output in_kind scope Employment_gross.InKindValuation
```

```catala
scope Test_InKind_Payer_Owned_Housing_Ten_Percent:
  definition in_kind.income_class equals PayerOwnedHousing
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $100,000
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $200,000
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $10,000
  assertion in_kind.taxable_in_kind_income = $10,000

scope Test_InKind_Payer_Owned_Housing_Capped_At_Ten_Percent_Of_Other_Compensations:
  definition in_kind.income_class equals PayerOwnedHousing
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $300,000
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $200,000
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $20,000
  assertion in_kind.taxable_in_kind_income = $20,000

scope Test_InKind_Payer_Owned_Housing_Revised_Catastral_Five_Percent:
  definition in_kind.income_class equals PayerOwnedHousing
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $100,000
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals true
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $200,000
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $5,000

scope Test_InKind_Payer_Owned_Housing_Without_Catastral_Value:
  definition in_kind.income_class equals PayerOwnedHousing
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals false
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $90,000
  definition in_kind.acquisition_value equals $80,000
  definition in_kind.remaining_employment_compensations equals $200,000
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $2,250

scope Test_InKind_Rented_Housing_Floor_Of_Payer_Owned_Rule:
  definition in_kind.income_class equals RentedHousing
  definition in_kind.amount_satisfied_by_payer equals $5,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $100,000
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $200,000
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $10,000

scope Test_InKind_Vehicle_Delivery_Acquisition_Cost:
  definition in_kind.income_class equals VehicleDelivery
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $30,000

scope Test_InKind_Vehicle_Use_Twenty_Percent:
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $6,000

scope Test_InKind_Vehicle_Use_Not_Owned_By_Payer:
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals false
  definition in_kind.vehicle_market_value_as_new equals $25,000
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $5,000

scope Test_InKind_Vehicle_Use_Thirty_Percent_Reduction:
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.30
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $4,200

scope Test_InKind_Vehicle_Use_Reduction_Capped_At_Thirty_Percent:
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.40
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $4,200

scope Test_InKind_Vehicle_Mixed_Use_AEAT_Example:
  # Manual práctico de Renta 2025, cap. 3, ejemplo 1 (pp. 216-217): 30.000 × 20 % × 80 % × 70 % =
  # 3.360; más 1.300 de ingreso a cuenta no repercutido, 4.660.
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.20
  definition in_kind.vehicle_private_use_share equals 0.70
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $1,300
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $3,360
  assertion in_kind.taxable_in_kind_income = $4,660

scope Test_InKind_Vehicle_Without_Private_Use:
  # Art. 42.1: sin utilización para fines particulares no hay renta en especie.
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 0.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $0
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Vehicle_Mixed_Use_Single_Rounding:
  # ADR 003 §3.d: 30.000,03 × 0,112 = 3.360,00336 → 3.360,00; redondear cada producto daría 3.360,01.
  definition in_kind.income_class equals VehicleUse
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $30,000.03
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.20
  definition in_kind.vehicle_private_use_share equals 0.70
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $3,360.00

scope Test_InKind_Subsidised_Loan_Interest_Difference:
  definition in_kind.income_class equals SubsidisedLoan
  definition in_kind.amount_satisfied_by_payer equals $0
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $1,000
  definition in_kind.legal_interest_amount equals $3,000
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $2,000

scope Test_InKind_Payer_Cost:
  definition in_kind.income_class equals PayerCost
  definition in_kind.amount_satisfied_by_payer equals $4,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $4,000

scope Test_InKind_Price_Offered_To_Public_Floor:
  definition in_kind.income_class equals PayerCost
  definition in_kind.amount_satisfied_by_payer equals $10,000
  definition in_kind.payer_is_usual_provider equals true
  definition in_kind.public_offer_price equals $12,000
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $12,000

scope Test_InKind_Price_Offered_Not_Applicable:
  definition in_kind.income_class equals PayerCost
  definition in_kind.amount_satisfied_by_payer equals $10,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $12,000
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $10,000

scope Test_InKind_Withholding_On_Account_Added:
  definition in_kind.income_class equals PayerCost
  definition in_kind.amount_satisfied_by_payer equals $10,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $2,000
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $12,000

scope Test_InKind_Withholding_Repercutido_Not_Added:
  definition in_kind.income_class equals PayerCost
  definition in_kind.amount_satisfied_by_payer equals $10,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $2,000
  definition in_kind.withholding_repercutido_to_recipient equals true
  assertion in_kind.taxable_in_kind_income = $10,000

scope Test_InKind_Cash_Delivered_Is_Monetary_Income:
  definition in_kind.income_class equals PayerCost
  definition in_kind.amount_satisfied_by_payer equals $10,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals true
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Training_Is_Not_In_Kind_Income:
  definition in_kind.income_class equals TrainingNotInKind
  definition in_kind.amount_satisfied_by_payer equals $5,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $500
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.valuation_amount = $0
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Accident_Insurance_Is_Not_In_Kind_Income:
  definition in_kind.income_class equals AccidentInsuranceNotInKind
  definition in_kind.amount_satisfied_by_payer equals $800
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $120
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Company_Canteen_Excess_Is_Taxable:
  definition in_kind.income_class equals CompanyCanteen
  definition in_kind.amount_satisfied_by_payer equals $260
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 20
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $220
  assertion in_kind.taxable_in_kind_income = $40

scope Test_InKind_Company_Canteen_Limit_Less_0_01:
  definition in_kind.income_class equals CompanyCanteen
  definition in_kind.amount_satisfied_by_payer equals $10.99
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $10.99
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Company_Canteen_Limit:
  definition in_kind.income_class equals CompanyCanteen
  definition in_kind.amount_satisfied_by_payer equals $11
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $11
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Company_Canteen_Limit_Plus_0_01:
  definition in_kind.income_class equals CompanyCanteen
  definition in_kind.amount_satisfied_by_payer equals $11.01
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $11
  assertion in_kind.taxable_in_kind_income = $0.01

scope Test_InKind_Health_Insurance_Limit_Less_0_01:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $499.99
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 1
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Health_Insurance_Limit:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $500
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 1
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Health_Insurance_Limit_Plus_0_01:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $500.01
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 1
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $500
  assertion in_kind.taxable_in_kind_income = $0.01

scope Test_InKind_Health_Insurance_Two_Persons:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $1,200
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 2
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $1,000
  assertion in_kind.taxable_in_kind_income = $200

scope Test_InKind_Health_Insurance_Disabled_Limit_Less_0_01:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $1,499.99
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 1
  definition in_kind.insured_disabled_persons equals 1
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Health_Insurance_Disabled_Limit:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $1,500
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 1
  definition in_kind.insured_disabled_persons equals 1
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Health_Insurance_Disabled_Limit_Plus_0_01:
  definition in_kind.income_class equals HealthInsurance
  definition in_kind.amount_satisfied_by_payer equals $1,500.01
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 1
  definition in_kind.insured_disabled_persons equals 1
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $1,500
  assertion in_kind.taxable_in_kind_income = $0.01

scope Test_InKind_Public_Transport_Limit_Less_0_01:
  definition in_kind.income_class equals PublicTransportCard
  definition in_kind.amount_satisfied_by_payer equals $1,499.99
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Public_Transport_Limit:
  definition in_kind.income_class equals PublicTransportCard
  definition in_kind.amount_satisfied_by_payer equals $1,500
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Public_Transport_Limit_Plus_0_01:
  definition in_kind.income_class equals PublicTransportCard
  definition in_kind.amount_satisfied_by_payer equals $1,500.01
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $1,500
  assertion in_kind.taxable_in_kind_income = $0.01

scope Test_InKind_Shares_Limit_Less_0_01:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $11,999.99
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Shares_Limit:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $12,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Shares_Limit_Plus_0_01:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $12,000.01
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $12,000
  assertion in_kind.taxable_in_kind_income = $0.01

scope Test_InKind_Shares_Emerging_Startup_Limit_Less_0_01:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $49,999.99
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals true
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Shares_Emerging_Startup_Limit:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $50,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals true
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.taxable_in_kind_income = $0

scope Test_InKind_Shares_Emerging_Startup_Limit_Plus_0_01:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $50,000.01
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals true
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $50,000
  assertion in_kind.taxable_in_kind_income = $0.01

scope Test_InKind_Shares_Over_Five_Percent_Loses_Exemption:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $13,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals true
  definition in_kind.owns_over_five_percent_of_company equals true
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $0
  assertion in_kind.taxable_in_kind_income = $13,000

scope Test_InKind_Shares_Offer_Not_Extended_Loses_Exemption:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $13,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals false
  definition in_kind.offer_extended_to_all_employees equals false
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $0
  assertion in_kind.taxable_in_kind_income = $13,000

scope Test_InKind_Shares_Emerging_Startup_Without_Identical_Offer:
  definition in_kind.income_class equals CompanyShares
  definition in_kind.amount_satisfied_by_payer equals $60,000
  definition in_kind.payer_is_usual_provider equals false
  definition in_kind.public_offer_price equals $0
  definition in_kind.catastral_value equals $0
  definition in_kind.catastral_value_available equals true
  definition in_kind.catastral_value_revised_last_ten_years equals false
  definition in_kind.administration_checked_value equals $0
  definition in_kind.acquisition_value equals $0
  definition in_kind.remaining_employment_compensations equals $0
  definition in_kind.vehicle_acquisition_cost equals $0
  definition in_kind.vehicle_owned_by_payer equals true
  definition in_kind.vehicle_market_value_as_new equals $0
  definition in_kind.vehicle_valuation_reduction_rate equals 0.0
  definition in_kind.vehicle_private_use_share equals 1.0
  definition in_kind.interest_paid equals $0
  definition in_kind.legal_interest_amount equals $0
  definition in_kind.meal_allowance_days equals 1
  definition in_kind.insured_persons equals 0
  definition in_kind.insured_disabled_persons equals 0
  definition in_kind.company_is_emerging_startup equals true
  definition in_kind.offer_extended_to_all_employees equals false
  definition in_kind.owns_over_five_percent_of_company equals false
  definition in_kind.payer_delivers_cash_to_acquire_the_goods equals false
  definition in_kind.withholding_on_account equals $0
  definition in_kind.withholding_repercutido_to_recipient equals false
  assertion in_kind.exempt_amount = $50,000
  assertion in_kind.taxable_in_kind_income = $10,000
```

