> Using Aragon_waiver_charge

# Pruebas de CCAA_ARAGON:2026:art-122-2

```catala
#[test]
declaration scope Test_AragonWaiverCharge_1:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  definition result.taxable_base equals $10,000.00
  assertion result.applicable = true
  assertion result.tax_charge = $200.00

#[test]
declaration scope Test_AragonWaiverCharge_2:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_2:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  definition result.taxable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonWaiverCharge_3:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_3:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  definition result.taxable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonWaiverCharge_4:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_4:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.real_estate_transfer equals false
  definition result.vat_article_20_two_waived equals true
  definition result.taxable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonWaiverCharge_5:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_5:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonWaiverCharge_6:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_6:
  definition result.first_copy equals false
  definition result.deed equals false
  definition result.real_estate_transfer equals false
  definition result.vat_article_20_two_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.applicable = false
  assertion result.tax_charge = $0.00

#[test]
declaration scope Test_AragonWaiverCharge_7:
  output result scope Aragon_waiver_charge.AragonWaiverCharge

scope Test_AragonWaiverCharge_7:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  definition result.taxable_base equals $0.00
  assertion result.applicable = true
  assertion result.tax_charge = $0.00
```
