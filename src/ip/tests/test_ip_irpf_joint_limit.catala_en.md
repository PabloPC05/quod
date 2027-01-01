> Using Ip_irpf_joint_limit

# Tests (Coder) — W5-IP-19 — Límite conjunto del 60 por ciento, exclusiones y reducción máxima del 80 por ciento

```catala
#[test]
declaration scope Test_Limit_60_Below:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Limit_60_Below:
  definition result.ip_gross_tax equals $40000.00
  definition result.irpf_gross_tax equals $20000.00
  definition result.irpf_general_taxable_base equals $99999.99
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $59999.99
  assertion result.reduction_amount = $0.01
  assertion result.net_gross_tax = $39999.99

#[test]
declaration scope Test_Limit_60_At:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Limit_60_At:
  definition result.ip_gross_tax equals $40000.00
  definition result.irpf_gross_tax equals $20000.00
  definition result.irpf_general_taxable_base equals $100000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60000.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $40000.00

#[test]
declaration scope Test_Limit_60_Above:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Limit_60_Above:
  definition result.ip_gross_tax equals $40000.00
  definition result.irpf_gross_tax equals $20000.00
  definition result.irpf_general_taxable_base equals $100000.01
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $60000.01
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $40000.00

#[test]
declaration scope Test_Limit_60_Zero:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Limit_60_Zero:
  definition result.ip_gross_tax equals $40000.00
  definition result.irpf_gross_tax equals $20000.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $0.00
  assertion result.excess_amount = $60,000.00

#[test]
declaration scope Test_Reduction_80_Zero:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_Zero:
  definition result.ip_gross_tax equals $0.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $0.00
  assertion result.net_gross_tax = $0.00

#[test]
declaration scope Test_Reduction_80_Below:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_Below:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $399.99
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $799.99

#[test]
declaration scope Test_Reduction_80_At:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_At:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $400.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $800.00

#[test]
declaration scope Test_Reduction_80_Above:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_Above:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $400.01
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $800.00

#[test]
declaration scope Test_Nonproductive_IP_Tax_Negative_One_Cent:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Nonproductive_IP_Tax_Negative_One_Cent:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals -$0.01
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.net_gross_tax = $600.00

#[test]
declaration scope Test_Nonproductive_IP_Tax_Zero:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Nonproductive_IP_Tax_Zero:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.net_gross_tax = $600.00

#[test]
declaration scope Test_Nonproductive_IP_Tax_One_Cent:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Nonproductive_IP_Tax_One_Cent:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $1.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.01
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  # ADR 086: 399,99 / 1.000; la reducción y la cuota neta no cambian en este caso.
  assertion result.reduction_share = 0.39999
  assertion result.net_gross_tax = $600.01

#[test]
declaration scope Test_Exclude_Long_Term_Gains:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Exclude_Long_Term_Gains:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $500.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $200.00
  definition result.long_term_gains_in_savings_base equals $100.00
  definition result.irpf_gross_tax_on_long_term_gains equals $50.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00

#[test]
declaration scope Test_Negative_Summands_Floor:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Negative_Summands_Floor:
  definition result.ip_gross_tax equals -$1.00
  definition result.irpf_gross_tax equals -$2.00
  definition result.irpf_general_taxable_base equals -$3.00
  definition result.irpf_savings_taxable_base equals -$4.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.net_gross_tax = $0.00
  assertion result.limit_amount = $0.00
  assertion result.quotas_considered = $0.00
  assertion result.excess_amount = $0.00
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_Joint_Filing_ProRata_Reduction:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Joint_Filing_ProRata_Reduction:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $500.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$1000.00; $500.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $2000.00
  assertion result.reduction_amount = $1200.00
  assertion result.reduction_share = (2.0 / 3.0)
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_Joint_Filing_ProRata_Rounding_Cents:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Joint_Filing_ProRata_Rounding_Cents:
  definition result.ip_gross_tax equals $0.02
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $0.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$0.02; $0.01]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.reduction_amount = $0.02
  assertion result.reduction_share = (2.0 / 3.0)
  assertion result.net_gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_Joint_Filing_Excludes_Family_Nonproducing_Assets:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Joint_Filing_Excludes_Family_Nonproducing_Assets:
  definition result.ip_gross_tax equals $1000.00
  definition result.irpf_gross_tax equals $0.00
  definition result.irpf_general_taxable_base equals $1000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$1000.00; $1000.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $600.00
  assertion result.quotas_considered = $1400.00
  assertion result.excess_amount = $800.00
  assertion result.reduction_amount = $800.00
  assertion result.net_gross_tax = $600.00
```

```catala
# ADR 086: la exclusión de bienes improductivos no reduce la base del tope del 80 %.
# Los tres casos mantienen el exceso en 799,99 / 800,00 / 800,01 euros.
#[test]
declaration scope Test_Reduction_80_Nonproductive_Below:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_Nonproductive_Below:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $699.99
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $100.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $1,399.99
  assertion result.excess_amount = $799.99
  assertion result.reduction_amount = $799.99
  assertion result.reduction_share = 0.79999
  assertion result.net_gross_tax = $200.01

#[test]
declaration scope Test_Reduction_80_Nonproductive_At:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_Nonproductive_At:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $700.00
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $100.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $1,400.00
  assertion result.excess_amount = $800.00
  assertion result.reduction_amount = $800.00
  assertion result.reduction_share = 0.8
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_Reduction_80_Nonproductive_Above:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Reduction_80_Nonproductive_Above:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $700.01
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $100.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  definition result.joint_filing_in_family_unit equals false
  definition result.family_unit_ip_gross_tax equals []
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $1,400.01
  assertion result.excess_amount = $800.01
  assertion result.reduction_amount = $800.00
  assertion result.reduction_share = 0.8
  assertion result.net_gross_tax = $200.00

#[test]
declaration scope Test_Joint_Filing_Nonproductive_Uses_Full_Gross_Cap:
  output result scope Ip_irpf_joint_limit.IpIrpfJointLimit

scope Test_Joint_Filing_Nonproductive_Uses_Full_Gross_Cap:
  definition result.ip_gross_tax equals $1,000.00
  definition result.irpf_gross_tax equals $800.00
  definition result.irpf_general_taxable_base equals $1,000.00
  definition result.irpf_savings_taxable_base equals $0.00
  definition result.long_term_gains_in_savings_base equals $0.00
  definition result.irpf_gross_tax_on_long_term_gains equals $0.00
  definition result.assets_not_producing_irpf_income_value equals $0.00
  definition result.ip_gross_tax_on_assets_not_producing_irpf_income equals $0.00
  definition result.joint_filing_in_family_unit equals true
  definition result.family_unit_ip_gross_tax equals [$1,000.00; $500.00]
  definition result.family_unit_ip_gross_tax_on_assets_not_producing_irpf_income equals $300.00
  assertion result.limit_amount = $600.00
  assertion result.quotas_considered = $2,000.00
  assertion result.excess_amount = $1,400.00
  assertion result.reduction_amount = $1,200.00
  assertion result.reduction_share = (2.0 / 3.0)
  assertion result.net_gross_tax = $200.00
```
