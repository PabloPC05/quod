> Using Galicia_tax_liability_2025

```catala
#[test]
declaration scope Test_GaliciaTaxLiability_Zero_Oracle_2025:
  output res content Galicia_tax_liability_2025.GaliciaTaxLiability2025

scope Test_GaliciaTaxLiability_Zero_Oracle_2025:
  definition res equals
    output of Galicia_tax_liability_2025.GaliciaTaxLiability2025 with {
      -- general_taxable_base: $0.00
      -- savings_taxable_base: $0.00
      -- regional_personal_and_family_allowance: $0.00
      -- article_68_2_to_68_5_deductions: $0.00
      -- regional_deductions: []
    }
  assertion (res.regional_gross_tax = $0.00)
  assertion (res.regional_net_tax_liability = $0.00)

#[test]
declaration scope Test_GaliciaTaxLiability_NegativeDeductionsFloor_Oracle_2025:
  output res content Galicia_tax_liability_2025.GaliciaTaxLiability2025

scope Test_GaliciaTaxLiability_NegativeDeductionsFloor_Oracle_2025:
  definition res equals
    output of Galicia_tax_liability_2025.GaliciaTaxLiability2025 with {
      -- general_taxable_base: $0.00
      -- savings_taxable_base: $0.00
      -- regional_personal_and_family_allowance: $0.00
      -- article_68_2_to_68_5_deductions: $1,000.00
      -- regional_deductions: [$100.00; ($0.00 - $500.00)]
    }
  assertion (res.regional_gross_tax = $0.00)
  assertion (res.regional_net_tax_liability = $0.00)

#[test]
declaration scope Test_GaliciaTaxLiability_PositiveAndNegativeDeductions_Oracle_2025:
  output res content Galicia_tax_liability_2025.GaliciaTaxLiability2025

scope Test_GaliciaTaxLiability_PositiveAndNegativeDeductions_Oracle_2025:
  definition res equals
    output of Galicia_tax_liability_2025.GaliciaTaxLiability2025 with {
      -- general_taxable_base: $10,000.00
      -- savings_taxable_base: $0.00
      -- regional_personal_and_family_allowance: $0.00
      -- article_68_2_to_68_5_deductions: $200.00
      -- regional_deductions: [$100.00; ($0.00 - $500.00)]
    }
  assertion (res.regional_general_gross_tax = $900.00)
  assertion (res.regional_net_tax_liability = $700.00)

#[test]
declaration scope Test_GaliciaTaxLiability_SavingsAbove300000_Oracle_2025:
  output res content Galicia_tax_liability_2025.GaliciaTaxLiability2025

scope Test_GaliciaTaxLiability_SavingsAbove300000_Oracle_2025:
  definition res equals
    output of Galicia_tax_liability_2025.GaliciaTaxLiability2025 with {
      -- general_taxable_base: $0.00
      -- savings_taxable_base: $300,000.01
      -- regional_personal_and_family_allowance: $0.00
      -- article_68_2_to_68_5_deductions: $0.00
      -- regional_deductions: []
    }
  assertion (res.regional_savings_gross_tax = $35,940.00)
  assertion (res.regional_net_tax_liability = $35,940.00)
```
