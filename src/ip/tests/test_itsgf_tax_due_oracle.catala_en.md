> Using Itsgf_tax_due

# Tests (Oracle) — W5-IP-25

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — art. 3.Quince y 3.Diecinueve L38/2022, ADR 055 §3

La cuota del IP efectivamente satisfecha se deduce después de límite y bonificación. Como fija el ADR 055, es la cuota ya reducida por el art. 31 LIP. La obligación de declarar depende de cuota positiva, incluso si el rendimiento del IP no está cedido.

```catala
#[test]
declaration scope Test_W5IP25_Cuota_IP_Deducida_Oracle:
  output result scope Itsgf_tax_due.ItsgfTaxDue

scope Test_W5IP25_Cuota_IP_Deducida_Oracle:
  definition result.net_gross_tax equals $100.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.ip_tax_actually_paid equals $40.00
  assertion result.quota_after_deductions = $100.00
  assertion result.ip_quota_deductible = $40.00
  assertion result.tax_due = $60.00
```

```catala
#[test]
declaration scope Test_W5IP25_Cuota_Cero_Oracle:
  output result scope Itsgf_tax_due.ItsgfTaxDue

scope Test_W5IP25_Cuota_Cero_Oracle:
  definition result.net_gross_tax equals $0.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.ip_tax_actually_paid equals $0.00
  assertion result.quota_after_deductions = $0.00
  assertion result.ip_quota_deductible = $0.00
  assertion result.tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W5IP25_Obligacion_Oracle:
  output result scope Itsgf_tax_due.ItsgfFilingObligation

scope Test_W5IP25_Obligacion_Oracle:
  definition result.tax_due equals $0.01
  definition result.ip_revenue_ceded_to_community equals false
  assertion result.filing_obligation = true
  assertion result.exempt_from_filing = false
```

```catala
#[test]
declaration scope Test_W5IP25_Exento_Oracle:
  output result scope Itsgf_tax_due.ItsgfFilingObligation

scope Test_W5IP25_Exento_Oracle:
  definition result.tax_due equals $0.00
  definition result.ip_revenue_ceded_to_community equals false
  assertion result.filing_obligation = false
  assertion result.exempt_from_filing = true
```

```catala
#[test]
declaration scope Test_W5IP25_Cuota_Negativa_Oracle:
  output result scope Itsgf_tax_due.ItsgfTaxDue
scope Test_W5IP25_Cuota_Negativa_Oracle:
  definition result.net_gross_tax equals -$1.00
  definition result.foreign_tax_deduction equals -$2.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.ip_tax_actually_paid equals -$3.00
  assertion result.quota_after_deductions = $0.00
  assertion result.ip_quota_deductible = $0.00
  assertion result.tax_due = $0.00
```
