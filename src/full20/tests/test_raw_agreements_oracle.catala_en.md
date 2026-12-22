> Using Raw_agreements

```catala

#[test]
declaration scope Oracle_RawAgreements_1:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_1:
  definition result.agreement_kind equals 1
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_2:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_2:
  definition result.agreement_kind equals 1
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $9.99
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_3:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_3:
  definition result.agreement_kind equals 1
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $10.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = false
  assertion result.void_agreement = false

#[test]
declaration scope Oracle_RawAgreements_4:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_4:
  definition result.agreement_kind equals 1
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $10.01
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_5:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_5:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_6:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_6:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $9.99
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_7:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_7:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $10.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = false
  assertion result.void_agreement = false

#[test]
declaration scope Oracle_RawAgreements_8:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_8:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals true
  definition result.agreed_base equals $10.01
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_9:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_9:
  definition result.agreement_kind equals 1
  definition result.premium_shift equals $0.01
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals false
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = true
  assertion result.base_invalid = false
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_10:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_10:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.01
  definition result.base_clause equals false
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = true
  assertion result.base_invalid = false
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_11:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_11:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $1.00
  definition result.contribution_shift equals $1.00
  definition result.base_clause equals true
  definition result.agreed_base equals $1.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = true
  assertion result.base_invalid = true
  assertion result.void_agreement = true

#[test]
declaration scope Oracle_RawAgreements_12:
  output result scope Raw_agreements.RawAgreements

scope Oracle_RawAgreements_12:
  definition result.agreement_kind equals 0
  definition result.premium_shift equals $0.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals false
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $10.00
  assertion result.payment_invalid = false
  assertion result.base_invalid = false
  assertion result.void_agreement = false
```
