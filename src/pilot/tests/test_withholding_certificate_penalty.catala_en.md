> Using Withholding_certificate_penalty

# Pruebas de LGT_58_2003:2026:art-206

```catala
#[test]
declaration scope Test_WithholdingCertificatePenalty_1:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_1:
  definition result.subject_income equals true
  definition result.withholding_practised equals true
  definition result.payment_on_account_practised equals false
  definition result.certificate_not_delivered equals true
  assertion result.infringement = true
  assertion result.minor_offence = true
  assertion result.fine = $150.00

#[test]
declaration scope Test_WithholdingCertificatePenalty_2:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_2:
  definition result.subject_income equals true
  definition result.withholding_practised equals false
  definition result.payment_on_account_practised equals true
  definition result.certificate_not_delivered equals true
  assertion result.infringement = true
  assertion result.minor_offence = true
  assertion result.fine = $150.00

#[test]
declaration scope Test_WithholdingCertificatePenalty_3:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_3:
  definition result.subject_income equals true
  definition result.withholding_practised equals true
  definition result.payment_on_account_practised equals true
  definition result.certificate_not_delivered equals true
  assertion result.infringement = true
  assertion result.minor_offence = true
  assertion result.fine = $150.00

#[test]
declaration scope Test_WithholdingCertificatePenalty_4:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_4:
  definition result.subject_income equals true
  definition result.withholding_practised equals false
  definition result.payment_on_account_practised equals false
  definition result.certificate_not_delivered equals true
  assertion result.infringement = false
  assertion result.minor_offence = false
  assertion result.fine = $0.00

#[test]
declaration scope Test_WithholdingCertificatePenalty_5:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_5:
  definition result.subject_income equals false
  definition result.withholding_practised equals true
  definition result.payment_on_account_practised equals false
  definition result.certificate_not_delivered equals true
  assertion result.infringement = false
  assertion result.minor_offence = false
  assertion result.fine = $0.00

#[test]
declaration scope Test_WithholdingCertificatePenalty_6:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_6:
  definition result.subject_income equals true
  definition result.withholding_practised equals true
  definition result.payment_on_account_practised equals false
  definition result.certificate_not_delivered equals false
  assertion result.infringement = false
  assertion result.minor_offence = false
  assertion result.fine = $0.00

#[test]
declaration scope Test_WithholdingCertificatePenalty_7:
  output result scope Withholding_certificate_penalty.WithholdingCertificatePenalty

scope Test_WithholdingCertificatePenalty_7:
  definition result.subject_income equals true
  definition result.withholding_practised equals false
  definition result.payment_on_account_practised equals true
  definition result.certificate_not_delivered equals false
  assertion result.infringement = false
  assertion result.minor_offence = false
  assertion result.fine = $0.00
```
