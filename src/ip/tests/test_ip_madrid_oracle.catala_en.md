> Module Test_Ip_madrid_Oracle
> Using Ip_madrid

# Oracle ciego — W7-IPC-14

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_14_Parameters_Oracle:
  output result scope Ip_madrid.IpMadridParameters

scope Test_W7_IPC_14_Parameters_Oracle:
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $700,000.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_14_ReliefZeroInputs_Oracle:
  output result scope Ip_madrid.IpMadridRelief

scope Test_W7_IPC_14_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
