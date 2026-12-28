> Module Test_Ip_cataluna_bonuses_Oracle
> Using Ip_cataluna_bonuses

# Oracle ciego — W7-IPC-17

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_17_ReliefZeroInputs_Oracle:
  output result scope Ip_cataluna_bonuses.IpCatalunaRelief

scope Test_W7_IPC_17_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.net_wealth equals $0.00
  definition result.protected_assets_value equals $0.00
  definition result.forest_assets_value equals $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
