> Using Isd_canarias_donation_protected

# W8-CA-13 · Oracle · Donaciones · patrimonio protegido

BOC-j-2009-90008, arts. 26 quinquies. ADR 083, §§ 1, 2 y 7.

La entrada es exclusivamente el exceso sujeto al ISD. A 123,45 € les corresponden 117,2775 € antes del redondeo. La falta de formalidades excluye la reducción.

## Exceso sujeto y acreditación

```catala
#[test]
declaration scope Test_W8_CA_13_Zero_Oracle:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift
scope Test_W8_CA_13_Zero_Oracle:
  definition result.protected_taxable_excess equals $0.00
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $0.00

#[test]
declaration scope Test_W8_CA_13_Cent_Oracle:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift
scope Test_W8_CA_13_Cent_Oracle:
  definition result.protected_taxable_excess equals $0.01
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $0.01

#[test]
declaration scope Test_W8_CA_13_Valid_Oracle:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift
scope Test_W8_CA_13_Valid_Oracle:
  definition result.protected_taxable_excess equals $123.45
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $117.28

# Tras rectificar −0,01 € quedan 123,44 € sujetos al ISD.
#[test]
declaration scope Test_W8_CA_13_CorrectedExcess_Oracle:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift
scope Test_W8_CA_13_CorrectedExcess_Oracle:
  definition result.protected_taxable_excess equals ($123.45 + (-$0.01))
  definition result.protected_estate_formalities equals true
  assertion result.protected_reduction = $117.27

#[test]
declaration scope Test_W8_CA_13_MissingFormalities_Oracle:
  output result scope Isd_canarias_donation_protected.IsdCanariasProtectedGift
scope Test_W8_CA_13_MissingFormalities_Oracle:
  definition result.protected_taxable_excess equals $123.45
  definition result.protected_estate_formalities equals false
  assertion result.protected_reduction = $0.00
```
