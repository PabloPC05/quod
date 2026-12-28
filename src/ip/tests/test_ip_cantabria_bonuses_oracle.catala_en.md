> Module Test_Ip_cantabria_bonuses_Oracle
> Using Ip_cantabria_bonuses

# Oracle ciego — W7-IPC-16

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_16_ReliefZeroInputs_Oracle:
  output result scope Ip_cantabria_bonuses.IpCantabriaRelief

scope Test_W7_IPC_16_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.liquidable_base equals $3,000,000.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $100,000.00
  assertion result.deductions_and_bonuses_amount = $100,000.00


```
