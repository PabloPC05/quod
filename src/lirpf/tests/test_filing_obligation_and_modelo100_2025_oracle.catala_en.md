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

```catala
#[test]
declaration scope FilingThresholdZeroPointsOracle_2025:
  output employment_zero content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output second_payer_zero content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output movable_zero content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output imputed_zero content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope FilingThresholdZeroPointsOracle_2025:
  definition employment_zero equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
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
  assertion employment_zero.applicable_employment_income_limit = $22000.00
  assertion employment_zero.filing_obligation = false

  definition second_payer_zero equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
    -- gross_employment_income: $16000.00
    -- employment_from_more_than_one_payer: true
    -- second_and_rest_payers_amount: $0.00
    -- only_passive_benefits_with_special_withholding_procedure: false
    -- compensatory_pension_or_food_annuities_received: false
    -- employment_payer_not_obliged_to_withhold: false
    -- employment_income_subject_to_fixed_withholding_rate: false
    -- movable_capital_and_withheld_gains_amount: $0.00
    -- imputed_real_estate_and_non_withheld_income_amount: $0.00
    -- obtains_income_outside_art_96_2_letters: false
    -- total_gross_income: $16000.00
    -- net_capital_loss_amount: $0.00
    -- obtains_imputed_income: false
    -- registered_in_reta_or_rem: false
    -- entitled_to_international_double_taxation_deduction: false
    -- base_reducing_contributions_made: false
    -- requests_refund_of_payments_on_account: false
  }
  assertion second_payer_zero.applicable_employment_income_limit = $22000.00
  assertion second_payer_zero.filing_obligation = false

  definition movable_zero equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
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
  assertion movable_zero.applicable_employment_income_limit = $22000.00
  assertion movable_zero.filing_obligation = false

  definition imputed_zero equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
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
  assertion imputed_zero.applicable_employment_income_limit = $22000.00
  assertion imputed_zero.filing_obligation = false

```

```catala
#[test]
declaration scope FilingThresholdBoundariesOracle_2025:
  output employment_limit_15876_0 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output employment_limit_15876_1 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output employment_limit_15876_2 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output second_payer_1500_0 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output second_payer_1500_1 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output second_payer_1500_2 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output movable_limit_1600_0 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output movable_limit_1600_1 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output movable_limit_1600_2 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output imputed_limit_1000_0 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output imputed_limit_1000_1 content Filing_obligation_and_modelo100_2025.FilingObligation2025
  output imputed_limit_1000_2 content Filing_obligation_and_modelo100_2025.FilingObligation2025

scope FilingThresholdBoundariesOracle_2025:
  definition employment_limit_15876_0 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $15875.99
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1500.01
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $15875.99
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion employment_limit_15876_0.applicable_employment_income_limit = $15876.00
  assertion employment_limit_15876_0.filing_obligation = false

  definition employment_limit_15876_1 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $15876.00
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1500.01
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $15876.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion employment_limit_15876_1.applicable_employment_income_limit = $15876.00
  assertion employment_limit_15876_1.filing_obligation = false

  definition employment_limit_15876_2 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $15876.01
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1500.01
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $15876.01
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion employment_limit_15876_2.applicable_employment_income_limit = $15876.00
  assertion employment_limit_15876_2.filing_obligation = true

  definition second_payer_1500_0 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $16000.00
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1499.99
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $16000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion second_payer_1500_0.applicable_employment_income_limit = $22000.00
  assertion second_payer_1500_0.filing_obligation = false

  definition second_payer_1500_1 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $16000.00
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1500.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $16000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion second_payer_1500_1.applicable_employment_income_limit = $22000.00
  assertion second_payer_1500_1.filing_obligation = false

  definition second_payer_1500_2 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $16000.00
      -- employment_from_more_than_one_payer: true
      -- second_and_rest_payers_amount: $1500.01
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $16000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion second_payer_1500_2.applicable_employment_income_limit = $15876.00
  assertion second_payer_1500_2.filing_obligation = true

  definition movable_limit_1600_0 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $1599.99
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $1599.99
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion movable_limit_1600_0.applicable_employment_income_limit = $22000.00
  assertion movable_limit_1600_0.filing_obligation = false

  definition movable_limit_1600_1 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $1600.00
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $1600.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion movable_limit_1600_1.applicable_employment_income_limit = $22000.00
  assertion movable_limit_1600_1.filing_obligation = false

  definition movable_limit_1600_2 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $1600.01
      -- imputed_real_estate_and_non_withheld_income_amount: $0.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $1600.01
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: false
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion movable_limit_1600_2.applicable_employment_income_limit = $22000.00
  assertion movable_limit_1600_2.filing_obligation = true

  definition imputed_limit_1000_0 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $999.99
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $999.99
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: true
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion imputed_limit_1000_0.applicable_employment_income_limit = $22000.00
  assertion imputed_limit_1000_0.filing_obligation = false

  definition imputed_limit_1000_1 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $1000.00
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $1000.00
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: true
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion imputed_limit_1000_1.applicable_employment_income_limit = $22000.00
  assertion imputed_limit_1000_1.filing_obligation = false

  definition imputed_limit_1000_2 equals output of Filing_obligation_and_modelo100_2025.FilingObligation2025 with {
      -- gross_employment_income: $0.00
      -- employment_from_more_than_one_payer: false
      -- second_and_rest_payers_amount: $0.00
      -- only_passive_benefits_with_special_withholding_procedure: false
      -- compensatory_pension_or_food_annuities_received: false
      -- employment_payer_not_obliged_to_withhold: false
      -- employment_income_subject_to_fixed_withholding_rate: false
      -- movable_capital_and_withheld_gains_amount: $0.00
      -- imputed_real_estate_and_non_withheld_income_amount: $1000.01
      -- obtains_income_outside_art_96_2_letters: false
      -- total_gross_income: $1000.01
      -- net_capital_loss_amount: $0.00
      -- obtains_imputed_income: true
      -- registered_in_reta_or_rem: false
      -- entitled_to_international_double_taxation_deduction: false
      -- base_reducing_contributions_made: false
      -- requests_refund_of_payments_on_account: false
  }
  assertion imputed_limit_1000_2.applicable_employment_income_limit = $22000.00
  assertion imputed_limit_1000_2.filing_obligation = true

```
