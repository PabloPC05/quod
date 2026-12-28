> Module Test_Ip_castilla_la_mancha_Oracle
> Using Ip_castilla_la_mancha

# Oracle ciego — W7-IPC-07

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_07_Parameters_Oracle:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaParameters

scope Test_W7_IPC_07_Parameters_Oracle:
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_07_ReliefZeroInputs_Oracle:
  output result scope Ip_castilla_la_mancha.IpCastillaLaManchaStateRelief

scope Test_W7_IPC_07_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
