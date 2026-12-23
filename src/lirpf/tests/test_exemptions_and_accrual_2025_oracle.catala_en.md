> Using Fiscal_types
> Using Exemptions_and_accrual_2025

```catala
#[test]
declaration scope Test_SeveranceZero_Oracle_2025:
  output res content Exemptions_and_accrual_2025.SeveranceExemption2025

scope Test_SeveranceZero_Oracle_2025:
  definition res equals
    output of Exemptions_and_accrual_2025.SeveranceExemption2025 with {
      -- severance_paid: $0.00
      -- mandatory_severance_amount: $200,000.00
      -- improper_dismissal_mandatory_amount: $200,000.00
      -- is_collective_or_objective_dismissal: false
      -- resumed_service_with_same_or_linked_employer: false
    }
  assertion (res.severance_exemption_limit = $180,000.00)
  assertion (res.exempt_severance_income = $0.00)
  assertion (res.taxable_severance_income = $0.00)

#[test]
declaration scope Test_SeveranceBelowStatutoryCap_Oracle_2025:
  output res content Exemptions_and_accrual_2025.SeveranceExemption2025

scope Test_SeveranceBelowStatutoryCap_Oracle_2025:
  definition res equals
    output of Exemptions_and_accrual_2025.SeveranceExemption2025 with {
      -- severance_paid: $179,999.99
      -- mandatory_severance_amount: $200,000.00
      -- improper_dismissal_mandatory_amount: $200,000.00
      -- is_collective_or_objective_dismissal: false
      -- resumed_service_with_same_or_linked_employer: false
    }
  assertion (res.severance_exemption_limit = $180,000.00)
  assertion (res.exempt_severance_income = $179,999.99)
  assertion (res.taxable_severance_income = $0.00)

#[test]
declaration scope Test_SeveranceAtStatutoryCap_Oracle_2025:
  output res content Exemptions_and_accrual_2025.SeveranceExemption2025

scope Test_SeveranceAtStatutoryCap_Oracle_2025:
  definition res equals
    output of Exemptions_and_accrual_2025.SeveranceExemption2025 with {
      -- severance_paid: $180,000.00
      -- mandatory_severance_amount: $200,000.00
      -- improper_dismissal_mandatory_amount: $200,000.00
      -- is_collective_or_objective_dismissal: false
      -- resumed_service_with_same_or_linked_employer: false
    }
  assertion (res.exempt_severance_income = $180,000.00)
  assertion (res.taxable_severance_income = $0.00)

#[test]
declaration scope Test_SeveranceAboveStatutoryCap_Oracle_2025:
  output res content Exemptions_and_accrual_2025.SeveranceExemption2025

scope Test_SeveranceAboveStatutoryCap_Oracle_2025:
  definition res equals
    output of Exemptions_and_accrual_2025.SeveranceExemption2025 with {
      -- severance_paid: $180,000.01
      -- mandatory_severance_amount: $200,000.00
      -- improper_dismissal_mandatory_amount: $200,000.00
      -- is_collective_or_objective_dismissal: false
      -- resumed_service_with_same_or_linked_employer: false
    }
  assertion (res.exempt_severance_income = $180,000.00)
  assertion (res.taxable_severance_income = $0.01)
```
