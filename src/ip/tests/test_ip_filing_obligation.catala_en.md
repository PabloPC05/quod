> Using Ip_filing_obligation

# Tests (Coder) — W5-IP-20 Autoliquidación y obligación de declarar: cuota a ingresar o patrimonio superior a 2.000.000 de euros

Pendiente.


```catala
#[test]
declaration scope Test_W5IP20_Generated_0:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_0:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.filing_obligation = false
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP20_Generated_1:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_1:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $1,999,999.99
  assertion result.filing_obligation = false
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP20_Generated_2:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_2:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $2,000,000.00
  assertion result.filing_obligation = false
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP20_Generated_3:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_3:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $2,000,000.01
  assertion result.filing_obligation = true
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP20_Generated_4:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_4:
  definition result.net_gross_tax equals $0.99
  definition result.deductions_and_bonuses_amount equals $1.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.filing_obligation = false
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP20_Generated_5:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_5:
  definition result.net_gross_tax equals $1.00
  definition result.deductions_and_bonuses_amount equals $1.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.filing_obligation = false
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP20_Generated_6:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Generated_6:
  definition result.net_gross_tax equals $1.01
  definition result.deductions_and_bonuses_amount equals $1.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.filing_obligation = true
  assertion result.tax_due = $0.01
```
