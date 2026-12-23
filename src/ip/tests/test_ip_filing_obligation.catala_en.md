> Using Ip_filing_obligation

# Tests (Coder) — W5-IP-20 Autoliquidación y obligación de declarar: cuota a ingresar o patrimonio superior a 2.000.000 de euros

```catala
#[test]
declaration scope Test_W5IP20_Assets_Threshold_Below_By_Cent:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Assets_Threshold_Below_By_Cent:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $1,999,999.99
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_W5IP20_Assets_Threshold_Exact:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Assets_Threshold_Exact:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $2,000,000.00
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_W5IP20_Assets_Threshold_Above_By_Cent:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Assets_Threshold_Above_By_Cent:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $2,000,000.01
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = true

#[test]
declaration scope Test_W5IP20_Zero_Assets_And_Zero_Quota:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Zero_Assets_And_Zero_Quota:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_W5IP20_Quota_To_Pay_Triggers_Filing:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Quota_To_Pay_Triggers_Filing:
  definition result.net_gross_tax equals $1.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $1.00
  assertion result.filing_obligation = true

#[test]
declaration scope Test_W5IP20_Quota_Threshold_One_Cent_Above_Zero:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Quota_Threshold_One_Cent_Above_Zero:
  definition result.net_gross_tax equals $0.01
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $0.01
  assertion result.filing_obligation = true

#[test]
declaration scope Test_W5IP20_Quota_Threshold_One_Cent_Below_Zero:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Quota_Threshold_One_Cent_Below_Zero:
  definition result.net_gross_tax equals -$0.01
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_W5IP20_Deductions_Leave_No_Quota_To_Pay:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Deductions_Leave_No_Quota_To_Pay:
  definition result.net_gross_tax equals $100.00
  definition result.deductions_and_bonuses_amount equals $100.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false

#[test]
declaration scope Test_W5IP20_Negative_Inputs_Are_Floored_At_Zero:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Negative_Inputs_Are_Floored_At_Zero:
  definition result.net_gross_tax equals -$0.01
  definition result.deductions_and_bonuses_amount equals -$2.00
  definition result.assets_and_rights_value equals -$0.01
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false
```
