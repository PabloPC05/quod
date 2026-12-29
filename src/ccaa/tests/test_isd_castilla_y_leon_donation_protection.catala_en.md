> Using Isd_castilla_y_leon_donation_protection

# W8-CL-06 · Pruebas del Coder · ISD 2026 · Castilla y León · Donaciones · patrimonio protegido y terrorismo

```catala
#[test]
declaration scope Test_W8CL06_Coder_Protected0:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Test_W8CL06_Coder_Protected0:
  definition result.protected_taxable_value equals $0.00
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $0.00

#[test]
declaration scope Test_W8CL06_Coder_Protected1:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Test_W8CL06_Coder_Protected1:
  definition result.protected_taxable_value equals $0.01
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $0.01

#[test]
declaration scope Test_W8CL06_Coder_Protected2:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Test_W8CL06_Coder_Protected2:
  definition result.protected_taxable_value equals $59,999.99
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $59,999.99

#[test]
declaration scope Test_W8CL06_Coder_Protected3:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Test_W8CL06_Coder_Protected3:
  definition result.protected_taxable_value equals $60,000.00
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $60,000.00

#[test]
declaration scope Test_W8CL06_Coder_Protected4:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Test_W8CL06_Coder_Protected4:
  definition result.protected_taxable_value equals $60,000.01
  definition result.valid_protected_estate equals true
  assertion result.protected_reduction = $60,000.00

#[test]
declaration scope Test_W8CL06_Coder_InvalidEstate:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Test_W8CL06_Coder_InvalidEstate:
  definition result.protected_taxable_value equals $60,000.00
  definition result.valid_protected_estate equals false
  assertion result.protected_reduction = $0.00

#[test]
declaration scope Test_W8CL06_Coder_Victim:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift

scope Test_W8CL06_Coder_Victim:
  definition result.taxable_base equals $100.00
  definition result.terrorism_victim equals true
  assertion result.victim_reduction = $99.00

#[test]
declaration scope Test_W8CL06_Coder_Other:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift

scope Test_W8CL06_Coder_Other:
  definition result.taxable_base equals $100.00
  definition result.terrorism_victim equals false
  assertion result.victim_reduction = $0.00

#[test]
declaration scope Test_W8CL06_Coder_NegativeNet:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonVictimGift

scope Test_W8CL06_Coder_NegativeNet:
  definition result.taxable_base equals -$0.01
  definition result.terrorism_victim equals true
  assertion result.victim_reduction = $0.00
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL06_Coder_NegativeProperty:
  output result scope Isd_castilla_y_leon_donation_protection.IsdCastillaYLeonProtectedGift

scope Reject_W8CL06_Coder_NegativeProperty:
  definition result.protected_taxable_value equals -$0.01
  definition result.valid_protected_estate equals true
```
