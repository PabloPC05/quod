> Using Isd_canarias_insurance

# W8-CA-03 · Oracle · Sucesiones · seguro de vida

BOC-j-2009-90008, arts. 21. ADR 083, §§ 1, 2 y 7.

El límite de 23.150 € rige una sola vez sobre el agregado ordinario de cada beneficiario. Los seguros excepcionales se añaden íntegros. La opción transitoria acreditada se comprueba por separado.

## Agregación por beneficiario, excepciones y opción

```catala
#[test]
declaration scope Test_W8_CA_03_Zero_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Zero_Oracle:
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $0.00

#[test]
declaration scope Test_W8_CA_03_Cent_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Cent_Oracle:
  definition result.eligible_life_insurance equals $0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $0.01

#[test]
declaration scope Test_W8_CA_03_Below_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Below_Oracle:
  definition result.eligible_life_insurance equals $23,149.99
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,149.99

#[test]
declaration scope Test_W8_CA_03_Limit_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Limit_Oracle:
  definition result.eligible_life_insurance equals $23,150.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,150.00

#[test]
declaration scope Test_W8_CA_03_Above_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Above_Oracle:
  definition result.eligible_life_insurance equals $23,150.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,150.00

# Dos contratos de 12.000 € y 11.150 € con rectificación de −0,01 € y suplemento de 0,02 €.
#[test]
declaration scope Test_W8_CA_03_Contracts_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Contracts_Oracle:
  definition result.eligible_life_insurance equals ($12,000.00 + $11,150.00 + (-$0.01) + $0.02)
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,150.00

#[test]
declaration scope Test_W8_CA_03_Exceptional_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Exceptional_Oracle:
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $60,000.00

#[test]
declaration scope Test_W8_CA_03_Mixed_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Mixed_Oracle:
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $83,150.00

#[test]
declaration scope Test_W8_CA_03_Transitional_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_Transitional_Oracle:
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.elects_transitional_regime equals true
  definition result.transitional_reduction equals $25,000.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $25,000.00

#[test]
declaration scope Test_W8_CA_03_OrdinaryElection_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_OrdinaryElection_Oracle:
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $25,000.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,150.00

#[test]
declaration scope Test_W8_CA_03_StateAdvantage_Oracle:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance
scope Test_W8_CA_03_StateAdvantage_Oracle:
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $25,000.00
  assertion result.life_insurance_reduction = $25,000.00
```
