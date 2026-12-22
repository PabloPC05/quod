> Using Ip_filing_obligation

```catala
#[test]
declaration scope Test_Oracle_W5IP20_Zero:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_Zero:
  definition result.net_gross_tax equals $0
  definition result.deductions_and_bonuses_amount equals $0
  definition result.assets_and_rights_value equals $0
  assertion (result.filing_obligation = false)
  assertion (result.tax_due = $0)

#[test]
declaration scope Test_Oracle_W5IP20_Below:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_Below:
  definition result.net_gross_tax equals $10
  definition result.deductions_and_bonuses_amount equals $10
  definition result.assets_and_rights_value equals $1,999,999.99
  assertion (result.filing_obligation = false)
  assertion (result.tax_due = $0)

#[test]
declaration scope Test_Oracle_W5IP20_At:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_At:
  definition result.net_gross_tax equals $10
  definition result.deductions_and_bonuses_amount equals $10
  definition result.assets_and_rights_value equals $2,000,000.00
  assertion (result.filing_obligation = false)
  assertion (result.tax_due = $0)

#[test]
declaration scope Test_Oracle_W5IP20_Above:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_Above:
  definition result.net_gross_tax equals $10
  definition result.deductions_and_bonuses_amount equals $10
  definition result.assets_and_rights_value equals $2,000,000.01
  assertion (result.filing_obligation = true)
  assertion (result.tax_due = $0)

#[test]
declaration scope Test_Oracle_W5IP20_NegativeBalance:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_NegativeBalance:
  definition result.net_gross_tax equals $10
  definition result.deductions_and_bonuses_amount equals $10.01
  definition result.assets_and_rights_value equals $0
  assertion (result.filing_obligation = false)
  assertion (result.tax_due = $0)

#[test]
declaration scope Test_Oracle_W5IP20_Cent:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_Cent:
  definition result.net_gross_tax equals $10
  definition result.deductions_and_bonuses_amount equals $9.99
  definition result.assets_and_rights_value equals $0
  assertion (result.filing_obligation = true)
  assertion (result.tax_due = $0.01)

#[test]
declaration scope Test_Oracle_W5IP20_CentAt:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_CentAt:
  definition result.net_gross_tax equals $0.01
  definition result.deductions_and_bonuses_amount equals $0
  definition result.assets_and_rights_value equals $2,000,000.00
  assertion (result.filing_obligation = true)
  assertion (result.tax_due = $0.01)

#[test]
declaration scope Test_Oracle_W5IP20_Both:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_Both:
  definition result.net_gross_tax equals $52.25
  definition result.deductions_and_bonuses_amount equals $7.31
  definition result.assets_and_rights_value equals $2,000,000.01
  assertion (result.filing_obligation = true)
  assertion (result.tax_due = $44.94)

#[test]
declaration scope Test_Oracle_W5IP20_ExcessRelief:
  result scope Ip_filing_obligation.IpFilingObligation

scope Test_Oracle_W5IP20_ExcessRelief:
  definition result.net_gross_tax equals $0
  definition result.deductions_and_bonuses_amount equals $0.01
  definition result.assets_and_rights_value equals $2,000,000.01
  assertion (result.filing_obligation = true)
  assertion (result.tax_due = $0)
```
