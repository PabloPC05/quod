> Using Isd_canarias_insurance

# W8-CA-03 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · seguro de vida

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA03_Negative.
declaration scope Reject_CA03_Negative:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Reject_CA03_Negative:
  definition result.eligible_life_insurance equals -$0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00

#[test]
declaration scope Test_CA03_Zero:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_Zero:
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $0.00

#[test]
declaration scope Test_CA03_Cent:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_Cent:
  definition result.eligible_life_insurance equals $0.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $0.01

#[test]
declaration scope Test_CA03_CapZero:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_CapZero:
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $0.00

#[test]
declaration scope Test_CA03_CapBelow:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_CapBelow:
  definition result.eligible_life_insurance equals $23,149.99
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,149.99

#[test]
declaration scope Test_CA03_CapAt:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_CapAt:
  definition result.eligible_life_insurance equals $23,150.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,150.00

#[test]
declaration scope Test_CA03_CapAbove:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_CapAbove:
  definition result.eligible_life_insurance equals $23,150.01
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $23,150.00

#[test]
declaration scope Test_CA03_Mixed:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_Mixed:
  definition result.eligible_life_insurance equals $30,000.00
  definition result.exceptional_life_insurance equals $100,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $123,150.00

#[test]
declaration scope Test_CA03_Exceptional:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_Exceptional:
  definition result.eligible_life_insurance equals $0.00
  definition result.exceptional_life_insurance equals $60,000.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $60,000.00

#[test]
declaration scope Test_CA03_StateAlternative:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_StateAlternative:
  definition result.eligible_life_insurance equals $100.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $0.00
  definition result.state_insurance_reduction equals $700.00
  assertion result.life_insurance_reduction = $700.00

#[test]
declaration scope Test_CA03_NoElection:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_NoElection:
  definition result.eligible_life_insurance equals $100.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.elects_transitional_regime equals false
  definition result.transitional_reduction equals $80.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $100.00

#[test]
declaration scope Test_CA03_Election:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_Election:
  definition result.eligible_life_insurance equals $100.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals true
  definition result.elects_transitional_regime equals true
  definition result.transitional_reduction equals $80.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $80.00

#[test]
declaration scope Test_CA03_NoEntitlement:
  output result scope Isd_canarias_insurance.IsdCanariasInsurance

scope Test_CA03_NoEntitlement:
  definition result.eligible_life_insurance equals $100.00
  definition result.exceptional_life_insurance equals $0.00
  definition result.transitional_insurance_relief_applies equals false
  definition result.elects_transitional_regime equals true
  definition result.transitional_reduction equals $80.00
  definition result.state_insurance_reduction equals $0.00
  assertion result.life_insurance_reduction = $100.00
```
