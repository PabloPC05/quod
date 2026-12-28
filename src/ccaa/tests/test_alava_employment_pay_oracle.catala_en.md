> Using Alava_employment_pay

# W2-VI-01 · Retribuciones dinerarias y en especie

ADR 081 · CCAA_ALAVA 15 · CCAA_ALAVA 16 · CCAA_ALAVA 17

```catala
#[test]
declaration scope Test_Alava_01_Zero_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Zero_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_TransportBelow_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_TransportBelow_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $1,499.99
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_TransportAt_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_TransportAt_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $1,500.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_TransportAbove_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_TransportAbove_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $1,500.01
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.01)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.01)

#[test]
declaration scope Test_Alava_01_SharesBelow_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_SharesBelow_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $11,999.99
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $11,999.99)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_SharesAt_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_SharesAt_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $12,000.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $12,000.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_SharesAbove_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_SharesAbove_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $12,000.01
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.01)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $12,000.00)
  assertion (result.ordinary_employment_income = $0.01)

#[test]
declaration scope Test_Alava_01_Rent300Zero_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent300Zero_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $0.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_Rent300Below_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent300Below_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $299.99
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_Rent300At_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent300At_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $300.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_Rent300Above_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent300Above_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $300.01
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.01)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.01)

#[test]
declaration scope Test_Alava_01_Rent700Zero_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent700Zero_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $0.00
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_Rent700Below_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent700Below_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $699.99
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_Rent700At_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent700At_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $700.00
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.00)

#[test]
declaration scope Test_Alava_01_Rent700Above_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Rent700Above_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $700.01
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $0.01)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $0.01)

#[test]
declaration scope Test_Alava_01_Month0_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Month0_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 0
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $500.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $500.00)

#[test]
declaration scope Test_Alava_01_Month23_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Month23_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 23
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $200.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $200.00)

#[test]
declaration scope Test_Alava_01_Month24_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Month24_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 24
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $200.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $200.00)

#[test]
declaration scope Test_Alava_01_Month25_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Month25_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 25
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $500.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $500.00)

#[test]
declaration scope Test_Alava_01_RentGapAndOwnership_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_RentGapAndOwnership_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 14
      -- employer_rent: $330.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    };
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 16
      -- employer_rent: $750.00
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    };
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 17
      -- employer_rent: $100.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: true
    };
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 25
      -- employer_rent: $400.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $580.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $580.00)

#[test]
declaration scope Test_Alava_01_MarketAndShares_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_MarketAndShares_Oracle:
  definition result.ordinary_cash_pay equals $1,000.00
  definition result.telework_reimbursement equals $350.00
  definition result.collective_agreement_limit equals $300.00
  definition result.market_value_of_telework_expenses equals $250.00
  definition result.other_taxable_benefits equals $40.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $300.00
  definition result.qualifying_loan_interest_benefit equals $200.00
  definition result.shares_under_g equals $1,200.00
  definition result.shares_under_k equals $12,100.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $1,100.00)
  assertion (result.taxable_benefits_in_kind = $240.00)
  assertion (result.excluded_shares_under_g = $1,200.00)
  assertion (result.excluded_shares_under_k = $12,000.00)
  assertion (result.ordinary_employment_income = $1,340.00)

#[test]
declaration scope Test_Alava_01_Agreement_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_Agreement_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $175.00
  definition result.collective_agreement_limit equals $150.00
  definition result.market_value_of_telework_expenses equals $200.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals []
  assertion (result.cash_employment_income = $25.00)
  assertion (result.taxable_benefits_in_kind = $0.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $25.00)

#[test]
declaration scope Test_Alava_01_NegativeRent_Oracle:
  result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_Alava_01_NegativeRent_Oracle:
  definition result.ordinary_cash_pay equals $0.00
  definition result.telework_reimbursement equals $0.00
  definition result.collective_agreement_limit equals $0.00
  definition result.market_value_of_telework_expenses equals $0.00
  definition result.other_taxable_benefits equals $10.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $0.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals $0.00
  definition result.housing_months equals [
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 25
      -- employer_rent: -$50.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }
  ]
  assertion (result.cash_employment_income = $0.00)
  assertion (result.taxable_benefits_in_kind = $10.00)
  assertion (result.excluded_shares_under_g = $0.00)
  assertion (result.excluded_shares_under_k = $0.00)
  assertion (result.ordinary_employment_income = $10.00)
```
