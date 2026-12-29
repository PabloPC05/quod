> Using Isd_canarias_donation_protected

# W8-CA-13 · Coder · ADR 083 · ISD 2026 · Canarias · Donaciones · patrimonio protegido

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA13_Negative.
declaration scope Reject_CA13_Negative:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift

scope Reject_CA13_Negative:
  definition result.protected_taxable_excess equals -$0.01
  definition result.protected_estate_formalities equals true

#[test]
declaration scope Test_CA13_Zero:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift

scope Test_CA13_Zero:
  definition result.protected_taxable_excess equals $0.00
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $0.00

#[test]
declaration scope Test_CA13_Cent:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift

scope Test_CA13_Cent:
  definition result.protected_taxable_excess equals $0.01
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $0.01

#[test]
declaration scope Test_CA13_Excess:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift

scope Test_CA13_Excess:
  definition result.protected_taxable_excess equals $100.00
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $95.00

#[test]
declaration scope Test_CA13_Formalities:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift

scope Test_CA13_Formalities:
  definition result.protected_taxable_excess equals $100.00
  definition result.protected_estate_formalities equals false
  assertion result.protected_reduction = $0.00

#[test]
declaration scope Test_CA13_Rounding:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift

scope Test_CA13_Rounding:
  definition result.protected_taxable_excess equals $0.11
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $0.10
```
