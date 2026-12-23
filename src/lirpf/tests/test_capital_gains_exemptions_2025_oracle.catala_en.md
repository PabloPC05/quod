> Using Fiscal_types
> Using Capital_gains_exemptions_2025

```catala
#[test]
declaration scope Test_PrimaryResidencePartialReinvestment_Oracle_2025:
  output res content Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025

scope Test_PrimaryResidencePartialReinvestment_Oracle_2025:
  definition res equals
    output of Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025 with {
      -- transmission_value: $300,000.00
      -- third_party_financing_used: true
      -- outstanding_loan_principal: $100,000.00
      -- capital_gain: $100,000.00
      -- reinvested_amount: $100,000.00
      -- new_home_is_primary_residence: true
      -- reinvestment_within_two_years: true
    }
  assertion (res.total_amount_obtained = $200,000.00)
  assertion (res.exempt_capital_gain = $50,000.00)

#[test]
declaration scope Test_PrimaryResidenceFullReinvestment_Oracle_2025:
  output res content Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025

scope Test_PrimaryResidenceFullReinvestment_Oracle_2025:
  definition res equals
    output of Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025 with {
      -- transmission_value: $200,000.00
      -- third_party_financing_used: false
      -- outstanding_loan_principal: $0.00
      -- capital_gain: $40,000.00
      -- reinvested_amount: $200,000.00
      -- new_home_is_primary_residence: true
      -- reinvestment_within_two_years: true
    }
  assertion (res.exempt_capital_gain = $40,000.00)

#[test]
declaration scope Test_PrimaryResidenceNoReinvestment_Oracle_2025:
  output res content Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025

scope Test_PrimaryResidenceNoReinvestment_Oracle_2025:
  definition res equals
    output of Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025 with {
      -- transmission_value: $200,000.00
      -- third_party_financing_used: false
      -- outstanding_loan_principal: $0.00
      -- capital_gain: $40,000.00
      -- reinvested_amount: $0.00
      -- new_home_is_primary_residence: true
      -- reinvestment_within_two_years: true
    }
  assertion (res.exempt_capital_gain = $0.00)

#[test]
declaration scope Test_PrimaryResidenceLateReinvestment_Oracle_2025:
  output res content Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025

scope Test_PrimaryResidenceLateReinvestment_Oracle_2025:
  definition res equals
    output of Capital_gains_exemptions_2025.PrimaryResidenceReinvestment2025 with {
      -- transmission_value: $200,000.00
      -- third_party_financing_used: false
      -- outstanding_loan_principal: $0.00
      -- capital_gain: $40,000.00
      -- reinvested_amount: $200,000.00
      -- new_home_is_primary_residence: true
      -- reinvestment_within_two_years: false
    }
  assertion (res.exempt_capital_gain = $0.00)
```
