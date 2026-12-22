> Using Madrid_notarial_vat_waiver

# Pruebas de CCAA_MADRID:2026:art-35

```catala
#[test]
declaration scope Test_MadridNotarialVatWaiver_1:
  output result scope Madrid_notarial_vat_waiver.MadridNotarialVatWaiver

scope Test_MadridNotarialVatWaiver_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  assertion result.applicable = true
  assertion result.rate = Present content 0.015

#[test]
declaration scope Test_MadridNotarialVatWaiver_2:
  output result scope Madrid_notarial_vat_waiver.MadridNotarialVatWaiver

scope Test_MadridNotarialVatWaiver_2:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  assertion result.applicable = true
  assertion result.rate = Present content 0.015

#[test]
declaration scope Test_MadridNotarialVatWaiver_3:
  output result scope Madrid_notarial_vat_waiver.MadridNotarialVatWaiver

scope Test_MadridNotarialVatWaiver_3:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridNotarialVatWaiver_4:
  output result scope Madrid_notarial_vat_waiver.MadridNotarialVatWaiver

scope Test_MadridNotarialVatWaiver_4:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals true
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridNotarialVatWaiver_5:
  output result scope Madrid_notarial_vat_waiver.MadridNotarialVatWaiver

scope Test_MadridNotarialVatWaiver_5:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.real_estate_transfer equals false
  definition result.vat_article_20_two_waived equals true
  assertion result.applicable = false
  assertion result.rate = Absent

#[test]
declaration scope Test_MadridNotarialVatWaiver_6:
  output result scope Madrid_notarial_vat_waiver.MadridNotarialVatWaiver

scope Test_MadridNotarialVatWaiver_6:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.real_estate_transfer equals true
  definition result.vat_article_20_two_waived equals false
  assertion result.applicable = false
  assertion result.rate = Absent
```
