> Using Ip_filing_obligation

# Tests (Oracle) — W5-IP-20

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — art. 37 LIP

La declaración se exige si la cuota, una vez deducciones y bonificaciones, es a ingresar; en otro caso se exige si el valor de bienes y derechos es estrictamente superior a 2.000.000 euros.

```catala
#[test]
declaration scope Test_W5IP20_Cuota_Ingresar_Oracle:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Cuota_Ingresar_Oracle:
  definition result.net_gross_tax equals $10.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $10.00
  assertion result.filing_obligation = true
```

```catala
#[test]
declaration scope Test_W5IP20_Cuota_Cero_Oracle:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Cuota_Cero_Oracle:
  definition result.net_gross_tax equals $10.00
  definition result.deductions_and_bonuses_amount equals $10.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false
```

```catala
#[test]
declaration scope Test_W5IP20_Bienes_Bajo_Oracle:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Bienes_Bajo_Oracle:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $1,999,999.99
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false
```

```catala
#[test]
declaration scope Test_W5IP20_Bienes_Exactos_Oracle:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Bienes_Exactos_Oracle:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $2,000,000.00
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = false
```

```catala
#[test]
declaration scope Test_W5IP20_Bienes_Sobre_Oracle:
  output result scope Ip_filing_obligation.IpFilingObligation

scope Test_W5IP20_Bienes_Sobre_Oracle:
  definition result.net_gross_tax equals $0.00
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $2,000,000.01
  assertion result.tax_due = $0.00
  assertion result.filing_obligation = true
```

```catala
#[test]
declaration scope Test_W5IP20_Cuota_Centimo_Oracle:
  output result scope Ip_filing_obligation.IpFilingObligation
scope Test_W5IP20_Cuota_Centimo_Oracle:
  definition result.net_gross_tax equals $0.01
  definition result.deductions_and_bonuses_amount equals $0.00
  definition result.assets_and_rights_value equals $0.00
  assertion result.tax_due = $0.01
  assertion result.filing_obligation = true
```
