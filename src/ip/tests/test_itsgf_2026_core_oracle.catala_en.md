> Module Test_itsgf_2026_core_oracle
> Using Fiscal_types
> Using Fiscal_math
> Using Itsgf_taxable_base
> Using Itsgf_gross_tax
> Using Itsgf_joint_limit
> Using Itsgf_tax_due

```catala
#[test]
declaration scope Test_ItsgfNetBase_AttributionAndDebts_Oracle:
  output res content Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_ItsgfNetBase_AttributionAndDebts_Oracle:
  definition res equals
    output of Itsgf_taxable_base.ItsgfNetTaxableBase with {
      -- assets_and_rights_value: $5,000,000.00
      -- real_charges_value: $100,000.00
      -- deductible_debts_value: $400,000.00
      -- attributed_share: 0.5
    }
  assertion (res.net_wealth = $4,500,000.00)
  assertion (res.taxable_base = $2,250,000.00)

#[test]
declaration scope Test_ItsgfNetBase_NegativeNetWealth_Oracle:
  output res content Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_ItsgfNetBase_NegativeNetWealth_Oracle:
  definition res equals
    output of Itsgf_taxable_base.ItsgfNetTaxableBase with {
      -- assets_and_rights_value: $100,000.00
      -- real_charges_value: $10,000.00
      -- deductible_debts_value: $200,000.00
      -- attributed_share: 1.0
    }
  assertion (res.net_wealth = -$110,000.00)
  # Conforme a ADR 003 §4.1 y art. 3.Ocho.1 L38/2022, la base imponible tiene suelo legal de 0 €.
  assertion (res.taxable_base = $0.00)

#[test]
declaration scope Test_ItsgfLiquidable_Minimum_Oracle:
  output res content Itsgf_gross_tax.ItsgfLiquidableBase

scope Test_ItsgfLiquidable_Minimum_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfLiquidableBase with {
      -- taxable_base: $700,000.00
    }
  assertion (res.liquidable_base = $0.00)

#[test]
declaration scope Test_ItsgfGrossTax_1_MinusCent_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_1_MinusCent_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $2,999,999.99
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $0.00)

#[test]
declaration scope Test_ItsgfGrossTax_1_At_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_1_At_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $3,000,000.00
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $0.00)

#[test]
declaration scope Test_ItsgfGrossTax_1_PlusCent_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_1_PlusCent_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $3,000,000.01
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $0.00)

#[test]
declaration scope Test_ItsgfGrossTax_2_MinusCent_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_2_MinusCent_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $5,347,998.02
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $39,915.97)

#[test]
declaration scope Test_ItsgfGrossTax_2_At_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_2_At_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $5,347,998.03
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $39,915.97)

#[test]
declaration scope Test_ItsgfGrossTax_2_PlusCent_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_2_PlusCent_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $5,347,998.04
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $39,915.97)

#[test]
declaration scope Test_ItsgfGrossTax_3_MinusCent_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_3_MinusCent_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $10,695,996.05
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $152,223.93)

#[test]
declaration scope Test_ItsgfGrossTax_3_At_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_3_At_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $10,695,996.06
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $152,223.93)

#[test]
declaration scope Test_ItsgfGrossTax_3_PlusCent_Oracle:
  output res content Itsgf_gross_tax.ItsgfGrossTax

scope Test_ItsgfGrossTax_3_PlusCent_Oracle:
  definition res equals
    output of Itsgf_gross_tax.ItsgfGrossTax with {
      -- liquidable_base: $10,695,996.07
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $3,000,000.00 -- applicable_rate: 0% }; Fiscal_math.ScaleBracket { -- bracket_floor: $3,000,000.00 -- bracket_width: Present content $2,347,998.03 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $152,223.93)

#[test]
declaration scope Test_ItsgfJointLimit_Excess_Oracle:
  output res content Itsgf_joint_limit.ItsgfJointLimit

scope Test_ItsgfJointLimit_Excess_Oracle:
  definition res equals
    output of Itsgf_joint_limit.ItsgfJointLimit with {
      -- itsgf_gross_tax: $50,000.00
      -- ip_gross_tax: $10,000.00
      -- irpf_gross_tax: $20,000.00
      -- irpf_general_taxable_base: $100,000.00
      -- irpf_savings_taxable_base: $0.00
      -- long_term_gains_in_savings_base: $0.00
      -- irpf_gross_tax_on_long_term_gains: $0.00
      -- itsgf_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- joint_filing_in_family_unit: false
      -- family_unit_itsgf_gross_tax: []
      -- family_unit_ip_gross_tax: []
      -- family_unit_ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income: $0.00
    }
  assertion (res.limit_amount = $60,000.00)
  assertion (res.excess_amount = $20,000.00)
  assertion (res.reduction_amount = $20,000.00)
  assertion (res.net_gross_tax = $30,000.00)

#[test]
declaration scope Test_ItsgfJointLimit_EightyPercentCeiling_Oracle:
  output res content Itsgf_joint_limit.ItsgfJointLimit

scope Test_ItsgfJointLimit_EightyPercentCeiling_Oracle:
  definition res equals
    output of Itsgf_joint_limit.ItsgfJointLimit with {
      -- itsgf_gross_tax: $10,000.00
      -- ip_gross_tax: $0.00
      -- irpf_gross_tax: $100,000.00
      -- irpf_general_taxable_base: $100,000.00
      -- irpf_savings_taxable_base: $0.00
      -- long_term_gains_in_savings_base: $0.00
      -- irpf_gross_tax_on_long_term_gains: $0.00
      -- itsgf_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- joint_filing_in_family_unit: false
      -- family_unit_itsgf_gross_tax: []
      -- ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- family_unit_ip_gross_tax: []
      -- family_unit_ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income: $0.00
    }
  assertion (res.limit_amount = $60,000.00)
  assertion (res.excess_amount = $50,000.00)
  assertion (res.reduction_amount = $8,000.00)
  assertion (res.net_gross_tax = $2,000.00)

#[test]
declaration scope Test_ItsgfJointLimit_FamilyProration_Oracle:
  output res content Itsgf_joint_limit.ItsgfJointLimit

scope Test_ItsgfJointLimit_FamilyProration_Oracle:
  definition res equals
    output of Itsgf_joint_limit.ItsgfJointLimit with {
      -- itsgf_gross_tax: $50,000.00
      -- ip_gross_tax: $10,000.00
      -- irpf_gross_tax: $20,000.00
      -- irpf_general_taxable_base: $100,000.00
      -- irpf_savings_taxable_base: $0.00
      -- long_term_gains_in_savings_base: $0.00
      -- irpf_gross_tax_on_long_term_gains: $0.00
      -- itsgf_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- joint_filing_in_family_unit: true
      -- family_unit_itsgf_gross_tax: [$50,000.00; $30,000.00]
      -- ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- family_unit_ip_gross_tax: [$10,000.00; $0.00]
      -- family_unit_ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- family_unit_itsgf_gross_tax_on_assets_not_producing_irpf_income: $0.00
    }
  assertion (res.limit_amount = $60,000.00)
  assertion (res.excess_amount = $50,000.00)
  assertion (res.reduction_amount = $31,250.00)
  assertion (res.net_gross_tax = $18,750.00)

#[test]
declaration scope Test_ItsgfTaxDue_Positive_Oracle:
  output res content Itsgf_tax_due.ItsgfTaxDue

scope Test_ItsgfTaxDue_Positive_Oracle:
  definition res equals
    output of Itsgf_tax_due.ItsgfTaxDue with {
      -- net_gross_tax: $50,000.00
      -- foreign_tax_deduction: $10,000.00
      -- ceuta_melilla_bonus: $5,000.00
      -- ip_tax_actually_paid: $20,000.00
    }
  assertion (res.quota_after_deductions = $35,000.00)
  assertion (res.ip_quota_deductible = $20,000.00)
  assertion (res.tax_due = $15,000.00)

#[test]
declaration scope Test_ItsgfTaxDue_FlooredAtZero_Oracle:
  output res content Itsgf_tax_due.ItsgfTaxDue

scope Test_ItsgfTaxDue_FlooredAtZero_Oracle:
  definition res equals
    output of Itsgf_tax_due.ItsgfTaxDue with {
      -- net_gross_tax: $20,000.00
      -- foreign_tax_deduction: $5,000.00
      -- ceuta_melilla_bonus: $2,000.00
      -- ip_tax_actually_paid: $30,000.00
    }
  assertion (res.quota_after_deductions = $13,000.00)
  assertion (res.ip_quota_deductible = $13,000.00)
  assertion (res.tax_due = $0.00)
```
