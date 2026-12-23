> Using Fiscal_types
> Using Filing_obligation_and_modelo100_2025

```catala
#[test]
declaration scope Test_FilingSinglePayerZero_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingSinglePayerZero_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $0.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
    }
  assertion (res.applicable_employment_income_limit = $22,000.00)
  assertion (res.filing_obligation = false)
  assertion (res.filing_required_to_request_refund = false)
  assertion (res.must_file = false)

#[test]
declaration scope Test_FilingSinglePayerBelowLimit_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingSinglePayerBelowLimit_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $21,999.99
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $21,999.99
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
    }
  assertion (res.applicable_employment_income_limit = $22,000.00)
  assertion (res.filing_obligation = false)
  assertion (res.must_file = false)

#[test]
declaration scope Test_FilingSinglePayerAtLimit_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingSinglePayerAtLimit_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $22,000.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $22,000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
    }
  assertion (res.filing_obligation = false)
  assertion (res.must_file = false)

#[test]
declaration scope Test_FilingSinglePayerAboveLimit_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingSinglePayerAboveLimit_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $22,000.01
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $22,000.01
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
    }
  assertion (res.filing_obligation = true)
  assertion (res.must_file = true)

#[test]
declaration scope Test_FilingSeveralPayersAt1510_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingSeveralPayersAt1510_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $15,876.01
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1,500.01
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $15,876.01
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
    }
  assertion (res.applicable_employment_income_limit = $15,876.00)
  assertion (res.filing_obligation = true)

#[test]
declaration scope Test_FilingSeveralPayersSecondAt1500_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingSeveralPayersSecondAt1500_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $22,000.00
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1,500.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $22,000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
    }
  assertion (res.applicable_employment_income_limit = $22,000.00)
  assertion (res.filing_obligation = false)

#[test]
declaration scope Test_FilingRefundRequest_Oracle_2025:
  output res content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope Test_FilingRefundRequest_Oracle_2025:
  definition res equals
    output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $10,000.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $10,000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: true
    }
  assertion (res.filing_obligation = false)
  assertion (res.filing_required_to_request_refund = true)
  assertion (res.must_file = true)
```
