> Using Madrid_notarial_general_charge

# Pruebas de CCAA_MADRID:2026:art-36 y su composición

```catala
#[test]
declaration scope Test_MadridNotarialGeneralCharge_1:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_1:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_2:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_2:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_3:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_3:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals true
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_4:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_4:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals true
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_5:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_5:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals true
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_6:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_6:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals true
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_7:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_7:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals true
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_8:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_8:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals true
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_9:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_9:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals true
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_10:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_10:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_11:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_11:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals true
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $75.00

#[test]
declaration scope Test_MadridNotarialGeneralCharge_12:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_12:
  definition result.first_copy equals false
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_13:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_13:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_14:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_14:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals true
  definition result.individual_buyer equals true
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_15:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_15:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals true
  definition result.individual_borrower equals true
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_16:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_16:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals true
  definition result.qualifying_sgr equals true
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_17:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_17:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals true
  definition result.rank_change equals true
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_18:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_18:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals true
  definition result.vat_exemption_waived equals true
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_19:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_19:
  definition result.first_copy equals true
  definition result.deed equals false
  definition result.notarial_record equals true
  definition result.housing_transfer equals true
  definition result.individual_buyer equals true
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $10,000.00
  assertion result.residual_rate = Absent
  assertion result.residual_charge = Absent

#[test]
declaration scope Test_MadridNotarialGeneralCharge_20:
  output result scope Madrid_notarial_general_charge.MadridNotarialGeneralCharge

scope Test_MadridNotarialGeneralCharge_20:
  definition result.first_copy equals true
  definition result.deed equals true
  definition result.notarial_record equals false
  definition result.housing_transfer equals false
  definition result.individual_buyer equals false
  definition result.home_loan_mortgage equals false
  definition result.individual_borrower equals false
  definition result.security_creation_or_change equals false
  definition result.qualifying_sgr equals false
  definition result.rank_change equals false
  definition result.property_transfer equals false
  definition result.vat_exemption_waived equals false
  definition result.taxable_base equals $0.00
  assertion result.residual_rate = Present content 0.0075
  assertion result.residual_charge = Present content $0.00
```
