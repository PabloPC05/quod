> Module Test_ip_2026_core_oracle
> Using Fiscal_types
> Using Fiscal_math
> Using Ip_liquidable_base
> Using Ip_gross_tax
> Using Ip_foreign_tax_and_ceuta_bonus
> Using Ip_irpf_joint_limit
> Using Ip_filing_obligation

```catala
#[test]
declaration scope Test_IpMinimum_Default_Oracle:
  output res content Ip_liquidable_base.IpExemptMinimum

scope Test_IpMinimum_Default_Oracle:
  definition res equals
    output of Ip_liquidable_base.IpExemptMinimum with {
      -- regional_minimum_approved: false
      -- regional_minimum_amount: $0.00
      -- taxes_under_real_obligation: false
    }
  assertion (res.exempt_minimum = $700,000.00)
  assertion (res.statutory_minimum_applied = true)

#[test]
declaration scope Test_IpMinimum_Regional_Oracle:
  output res content Ip_liquidable_base.IpExemptMinimum

scope Test_IpMinimum_Regional_Oracle:
  definition res equals
    output of Ip_liquidable_base.IpExemptMinimum with {
      -- regional_minimum_approved: true
      -- regional_minimum_amount: $300,000.00
      -- taxes_under_real_obligation: false
    }
  assertion (res.exempt_minimum = $300,000.00)
  assertion (res.statutory_minimum_applied = false)

#[test]
declaration scope Test_IpLiquidable_ZeroAtMinimum_Oracle:
  output res content Ip_liquidable_base.IpLiquidableBase

scope Test_IpLiquidable_ZeroAtMinimum_Oracle:
  definition res equals
    output of Ip_liquidable_base.IpLiquidableBase with {
      -- taxable_base: $700,000.00
      -- exempt_minimum: $700,000.00
    }
  assertion (res.liquidable_base = $0.00)

#[test]
declaration scope Test_IpLiquidable_BelowMinimum_Oracle:
  output res content Ip_liquidable_base.IpLiquidableBase

scope Test_IpLiquidable_BelowMinimum_Oracle:
  definition res equals
    output of Ip_liquidable_base.IpLiquidableBase with {
      -- taxable_base: $699,999.99
      -- exempt_minimum: $700,000.00
    }
  assertion (res.liquidable_base = $0.00)

#[test]
declaration scope Test_IpGrossTax_0_Zero_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_0_Zero_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $0.00
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $0.00)

#[test]
declaration scope Test_IpGrossTax_1_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_1_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $167,129.44
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $334.26)

#[test]
declaration scope Test_IpGrossTax_1_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_1_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $167,129.45
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $334.26)

#[test]
declaration scope Test_IpGrossTax_1_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_1_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $167,129.46
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $334.26)

#[test]
declaration scope Test_IpGrossTax_2_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_2_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $334,252.87
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $835.63)

#[test]
declaration scope Test_IpGrossTax_2_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_2_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $334,252.88
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $835.63)

#[test]
declaration scope Test_IpGrossTax_2_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_2_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $334,252.89
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $835.63)

#[test]
declaration scope Test_IpGrossTax_3_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_3_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $668,499.74
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $2,506.86)

#[test]
declaration scope Test_IpGrossTax_3_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_3_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $668,499.75
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $2,506.86)

#[test]
declaration scope Test_IpGrossTax_3_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_3_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $668,499.76
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $2,506.86)

#[test]
declaration scope Test_IpGrossTax_4_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_4_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $1,336,999.50
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $8,523.36)

#[test]
declaration scope Test_IpGrossTax_4_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_4_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $1,336,999.51
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $8,523.36)

#[test]
declaration scope Test_IpGrossTax_4_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_4_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $1,336,999.52
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $8,523.36)

#[test]
declaration scope Test_IpGrossTax_5_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_5_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $2,673,999.00
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $25,904.35)

#[test]
declaration scope Test_IpGrossTax_5_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_5_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $2,673,999.01
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $25,904.35)

#[test]
declaration scope Test_IpGrossTax_5_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_5_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $2,673,999.02
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $25,904.35)

#[test]
declaration scope Test_IpGrossTax_6_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_6_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $5,347,998.02
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $71,362.33)

#[test]
declaration scope Test_IpGrossTax_6_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_6_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $5,347,998.03
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $71,362.33)

#[test]
declaration scope Test_IpGrossTax_6_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_6_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $5,347,998.04
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $71,362.33)

#[test]
declaration scope Test_IpGrossTax_7_MinusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_7_MinusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $10,695,996.05
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $183,670.29)

#[test]
declaration scope Test_IpGrossTax_7_At_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_7_At_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $10,695,996.06
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $183,670.29)

#[test]
declaration scope Test_IpGrossTax_7_PlusCent_Oracle:
  output res content Ip_gross_tax.IpGrossTax

scope Test_IpGrossTax_7_PlusCent_Oracle:
  definition res equals
    output of Ip_gross_tax.IpGrossTax with {
      -- liquidable_base: $10,695,996.07
      -- scale_brackets: [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Present content $167,129.45 -- applicable_rate: 0.2% }; Fiscal_math.ScaleBracket { -- bracket_floor: $167,129.45 -- bracket_width: Present content $167,123.43 -- applicable_rate: 0.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $334,252.88 -- bracket_width: Present content $334,246.87 -- applicable_rate: 0.5% }; Fiscal_math.ScaleBracket { -- bracket_floor: $668,499.75 -- bracket_width: Present content $668,499.76 -- applicable_rate: 0.9% }; Fiscal_math.ScaleBracket { -- bracket_floor: $1,336,999.51 -- bracket_width: Present content $1,336,999.50 -- applicable_rate: 1.3% }; Fiscal_math.ScaleBracket { -- bracket_floor: $2,673,999.01 -- bracket_width: Present content $2,673,999.02 -- applicable_rate: 1.7% }; Fiscal_math.ScaleBracket { -- bracket_floor: $5,347,998.03 -- bracket_width: Present content $5,347,998.03 -- applicable_rate: 2.1% }; Fiscal_math.ScaleBracket { -- bracket_floor: $10,695,996.06 -- bracket_width: Absent -- applicable_rate: 3.5% }]
    }
  assertion (res.gross_tax = $183,670.29)

#[test]
declaration scope Test_IpForeignTax_MinimumOfTwoLimits_Oracle:
  output res content Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction

scope Test_IpForeignTax_MinimumOfTwoLimits_Oracle:
  definition res equals
    output of Ip_foreign_tax_and_ceuta_bonus.IpForeignTaxDeduction with {
      -- foreign_tax_paid: $600.00
      -- gross_tax: $1,000.00
      -- liquidable_base: $10,000.00
      -- foreign_taxed_liquidable_base: $5,000.00
      -- international_treaty_provides_otherwise: false
      -- treaty_deduction_amount: $0.00
    }
  assertion (res.effective_average_rate = 10.0)
  assertion (res.deduction_amount = $500.00)

#[test]
declaration scope Test_IpCeutaBonus_ResidentShare_Oracle:
  output res content Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_IpCeutaBonus_ResidentShare_Oracle:
  definition res equals
    output of Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus with {
      -- ceuta_melilla_assets_value: $25,000.00
      -- total_computable_assets_value: $100,000.00
      -- gross_tax: $1,000.00
      -- taxpayer_resides_in_city: true
      -- shares_or_permanent_establishment_in_city: false
    }
  assertion (res.asset_share = 0.25)
  assertion (res.bonus_amount = $187.50)

#[test]
declaration scope Test_IpCeutaBonus_ZeroAssets_Oracle:
  output res content Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus

scope Test_IpCeutaBonus_ZeroAssets_Oracle:
  definition res equals
    output of Ip_foreign_tax_and_ceuta_bonus.IpCeutaMelillaBonus with {
      -- ceuta_melilla_assets_value: $0.00
      -- total_computable_assets_value: $0.00
      -- gross_tax: $1,000.00
      -- taxpayer_resides_in_city: true
      -- shares_or_permanent_establishment_in_city: false
    }
  assertion (res.asset_share = 0.0)
  assertion (res.bonus_amount = $0.00)

#[test]
declaration scope Test_IpJointLimit_ExcessAndReduction_Oracle:
  output res content Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_IpJointLimit_ExcessAndReduction_Oracle:
  definition res equals
    output of Ip_irpf_joint_limit.IpIrpfJointLimit with {
      -- ip_gross_tax: $50,000.00
      -- irpf_gross_tax: $30,000.00
      -- irpf_general_taxable_base: $100,000.00
      -- irpf_savings_taxable_base: $0.00
      -- long_term_gains_in_savings_base: $0.00
      -- irpf_gross_tax_on_long_term_gains: $0.00
      -- assets_not_producing_irpf_income_value: $0.00
      -- ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- joint_filing_in_family_unit: false
      -- family_unit_ip_gross_tax: []
      -- family_unit_ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
    }
  assertion (res.limit_amount = $60,000.00)
  assertion (res.quotas_considered = $80,000.00)
  assertion (res.excess_amount = $20,000.00)
  assertion (res.reduction_amount = $20,000.00)
  assertion (res.reduction_share = 0.4)
  assertion (res.net_gross_tax = $30,000.00)

#[test]
declaration scope Test_IpJointLimit_NoExcess_Oracle:
  output res content Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_IpJointLimit_NoExcess_Oracle:
  definition res equals
    output of Ip_irpf_joint_limit.IpIrpfJointLimit with {
      -- ip_gross_tax: $10,000.00
      -- irpf_gross_tax: $30,000.00
      -- irpf_general_taxable_base: $100,000.00
      -- irpf_savings_taxable_base: $0.00
      -- long_term_gains_in_savings_base: $0.00
      -- irpf_gross_tax_on_long_term_gains: $0.00
      -- assets_not_producing_irpf_income_value: $0.00
      -- ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
      -- joint_filing_in_family_unit: false
      -- family_unit_ip_gross_tax: []
      -- family_unit_ip_gross_tax_on_assets_not_producing_irpf_income: $0.00
    }
  assertion (res.limit_amount = $60,000.00)
  assertion (res.excess_amount = $0.00)
  assertion (res.reduction_amount = $0.00)
  assertion (res.net_gross_tax = $10,000.00)

#[test]
declaration scope Test_IpFiling_Below_Threshold_Oracle:
  output res content Ip_filing_obligation.IpFilingObligation

scope Test_IpFiling_Below_Threshold_Oracle:
  definition res equals
    output of Ip_filing_obligation.IpFilingObligation with {
      -- net_gross_tax: $0.00
      -- deductions_and_bonuses_amount: $0.00
      -- assets_and_rights_value: $1,999,999.99
    }
  assertion (res.filing_obligation = false)
  assertion (res.tax_due = $0.00)

#[test]
declaration scope Test_IpFiling_At_Threshold_Oracle:
  output res content Ip_filing_obligation.IpFilingObligation

scope Test_IpFiling_At_Threshold_Oracle:
  definition res equals
    output of Ip_filing_obligation.IpFilingObligation with {
      -- net_gross_tax: $0.00
      -- deductions_and_bonuses_amount: $0.00
      -- assets_and_rights_value: $2,000,000.00
    }
  assertion (res.filing_obligation = false)
  assertion (res.tax_due = $0.00)

#[test]
declaration scope Test_IpFiling_Above_Threshold_Oracle:
  output res content Ip_filing_obligation.IpFilingObligation

scope Test_IpFiling_Above_Threshold_Oracle:
  definition res equals
    output of Ip_filing_obligation.IpFilingObligation with {
      -- net_gross_tax: $0.00
      -- deductions_and_bonuses_amount: $0.00
      -- assets_and_rights_value: $2,000,000.01
    }
  assertion (res.filing_obligation = true)
  assertion (res.tax_due = $0.00)

#[test]
declaration scope Test_IpFiling_TaxDue_Oracle:
  output res content Ip_filing_obligation.IpFilingObligation

scope Test_IpFiling_TaxDue_Oracle:
  definition res equals
    output of Ip_filing_obligation.IpFilingObligation with {
      -- net_gross_tax: $100.00
      -- deductions_and_bonuses_amount: $40.00
      -- assets_and_rights_value: $1.00
    }
  assertion (res.filing_obligation = true)
  assertion (res.tax_due = $60.00)
```
