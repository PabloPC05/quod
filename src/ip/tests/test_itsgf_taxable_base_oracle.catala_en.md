> Using Itsgf_taxable_base

# Tests (Oracle) — W5-IP-22

Oracle ciego: casos calculados desde las fuentes fijadas y la spec congelada; no se han consultado módulos ni tests del Coder.

## Casos frontera — art. 3.Siete y 3.Ocho L38/2022

La base es la parte atribuida del patrimonio neto; el patrimonio neto resta cargas reales y deudas. Las operaciones compuestas se mantienen en decimal hasta la conversión final a money.

```catala
#[test]
declaration scope Test_W5IP22_Base_Simple_Oracle:
  output result scope Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_W5IP22_Base_Simple_Oracle:
  definition result.assets_and_rights_value equals $1,000.00
  definition result.real_charges_value equals $200.00
  definition result.deductible_debts_value equals $300.00
  definition result.attributed_share equals 50%
  assertion result.net_wealth = $500.00
  assertion result.taxable_base = $250.00
```

```catala
#[test]
declaration scope Test_W5IP22_Atribucion_Cero_Oracle:
  output result scope Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_W5IP22_Atribucion_Cero_Oracle:
  definition result.assets_and_rights_value equals $1,000.00
  definition result.real_charges_value equals $0.00
  definition result.deductible_debts_value equals $0.00
  definition result.attributed_share equals 0%
  assertion result.net_wealth = $1,000.00
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W5IP22_Negativo_Oracle:
  output result scope Itsgf_taxable_base.ItsgfNetTaxableBase

scope Test_W5IP22_Negativo_Oracle:
  definition result.assets_and_rights_value equals $100.00
  definition result.real_charges_value equals $200.00
  definition result.deductible_debts_value equals $50.00
  definition result.attributed_share equals 100%
  assertion result.net_wealth = -$150.00
  assertion result.taxable_base = $0.00
```
