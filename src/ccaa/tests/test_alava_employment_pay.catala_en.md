> Using Alava_employment_pay

# W2-VI-01 · Retribuciones dinerarias y en especie · Coder

```catala
#[test]
declaration scope Test_VI01_transport_0:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_transport_0:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_transport_1499_99:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_transport_1499_99:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_transport_1500:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_transport_1500:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_transport_1500_01:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_transport_1500_01:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.01
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.01
```

```catala
#[test]
declaration scope Test_VI01_shares_0:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_shares_0:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_shares_11999_99:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_shares_11999_99:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $11,999.99
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_shares_12000:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_shares_12000:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $12,000.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_shares_12000_01:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_shares_12000_01:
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
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.01
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $12,000.00
  assertion result.ordinary_employment_income = $0.01
```

```catala
#[test]
declaration scope Test_VI01_housing_0:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_housing_0:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $0.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_housing_299_99:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_housing_299_99:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $299.99
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_housing_300:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_housing_300:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $300.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_housing_300_01:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_housing_300_01:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $300.01
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.01
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.01
```

```catala
#[test]
declaration scope Test_VI01_limited_0:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_limited_0:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $0.00
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_limited_699_99:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_limited_699_99:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $699.99
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_limited_700:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_limited_700:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $700.00
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.00
```

```catala
#[test]
declaration scope Test_VI01_limited_700_01:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_limited_700_01:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $700.01
      -- reference_rent_limit_met: true
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $0.01
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $0.01
```

```catala
#[test]
declaration scope Test_VI01_month_0:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_month_0:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 0
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $500.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $500.00
```

```catala
#[test]
declaration scope Test_VI01_month_23:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_month_23:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 23
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $200.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $200.00
```

```catala
#[test]
declaration scope Test_VI01_month_24:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_month_24:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 24
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $200.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $200.00
```

```catala
#[test]
declaration scope Test_VI01_month_25:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_month_25:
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
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 25
      -- employer_rent: $500.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    }]
  assertion result.cash_employment_income = $0.00
  assertion result.taxable_benefits_in_kind = $500.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $500.00
```

```catala
#[test]
declaration scope Test_VI01_components:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_components:
  definition result.ordinary_cash_pay equals $1,000.00
  definition result.telework_reimbursement equals $400.00
  definition result.collective_agreement_limit equals $300.00
  definition result.market_value_of_telework_expenses equals $320.00
  definition result.other_taxable_benefits equals $15.00
  definition result.public_transport_under_agreement equals $1,600.00
  definition result.loan_interest_benefit equals $500.00
  definition result.qualifying_loan_interest_benefit equals $400.00
  definition result.shares_under_g equals $450.00
  definition result.shares_under_k equals $12,100.00
  definition result.housing_months equals
    [Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 1
      -- employer_rent: $350.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: false
    };
    Alava_employment_pay.AlavaHousingMonth {
      -- month_since_first_payment: 2
      -- employer_rent: $250.00
      -- reference_rent_limit_met: false
      -- employer_owns_home: true
    }]
  assertion result.cash_employment_income = $1,100.00
  assertion result.taxable_benefits_in_kind = $615.00
  assertion result.excluded_shares_under_g = $450.00
  assertion result.excluded_shares_under_k = $12,000.00
  assertion result.ordinary_employment_income = $1,715.00
```

```catala
#[test]
declaration scope Test_VI01_market_limit:
  output result scope Alava_employment_pay.AlavaEmploymentPay

scope Test_VI01_market_limit:
  definition result.ordinary_cash_pay equals (-$50.00)
  definition result.telework_reimbursement equals $60.00
  definition result.collective_agreement_limit equals $80.00
  definition result.market_value_of_telework_expenses equals $35.00
  definition result.other_taxable_benefits equals $0.00
  definition result.public_transport_under_agreement equals $0.00
  definition result.loan_interest_benefit equals $0.00
  definition result.qualifying_loan_interest_benefit equals $100.00
  definition result.shares_under_g equals $0.00
  definition result.shares_under_k equals (-$10.00)
  definition result.housing_months equals []
  assertion result.cash_employment_income = $25.00
  assertion result.taxable_benefits_in_kind = $0.00
  assertion result.excluded_shares_under_g = $0.00
  assertion result.excluded_shares_under_k = $0.00
  assertion result.ordinary_employment_income = $25.00
```
