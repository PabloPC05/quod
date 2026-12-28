> Module Test_Ip_andalucia_Oracle
> Using Ip_andalucia
> Using Fiscal_types

# Oracle ciego — W7-IPC-01

Casos calculados manualmente desde la spec congelada, ADR 080 y las fuentes fijadas. No se consultó código ni pruebas del Coder.

```catala
#[test]
declaration scope Test_W7_IPC_01_NoDisability_Oracle:
  output result scope Ip_andalucia.IpAndaluciaParameters

scope Test_W7_IPC_01_NoDisability_Oracle:
  definition result.disability_level equals Fiscal_types.DisabilityLevel.None
  assertion result.regional_minimum_approved = false
  assertion result.regional_minimum_amount = $0.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_01_Disability33_Oracle:
  output result scope Ip_andalucia.IpAndaluciaParameters

scope Test_W7_IPC_01_Disability33_Oracle:
  definition result.disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $1,250,000.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_01_Disability65_Oracle:
  output result scope Ip_andalucia.IpAndaluciaParameters

scope Test_W7_IPC_01_Disability65_Oracle:
  definition result.disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  assertion result.regional_minimum_approved = true
  assertion result.regional_minimum_amount = $1,500,000.00
  assertion result.regional_scale_approved = false
  assertion result.regional_scale_brackets = []


#[test]
declaration scope Test_W7_IPC_01_ReliefZeroInputs_Oracle:
  output result scope Ip_andalucia.IpAndaluciaRelief

scope Test_W7_IPC_01_ReliefZeroInputs_Oracle:
  definition result.net_gross_tax equals $100,000.00
  definition result.foreign_tax_deduction equals $0.00
  definition result.ceuta_melilla_bonus equals $0.00
  definition result.itsgf_net_gross_tax equals $0.00
  definition result.claims_difference_bonus equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.deductions_and_bonuses_amount = $0.00


```
