> Using Raw_agreements

```catala
#[test]
declaration scope Check_RawAgreements_0:
  output result scope Raw_agreements.RawAgreements
scope Check_RawAgreements_0:
  definition result.agreement_kind equals 0
  definition result.premium_shift equals $1.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals false
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $0.00
  assertion result.void_agreement = false

#[test]
declaration scope Check_RawAgreements_1:
  output result scope Raw_agreements.RawAgreements
scope Check_RawAgreements_1:
  definition result.agreement_kind equals 1
  definition result.premium_shift equals $1.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals false
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $0.00
  assertion result.void_agreement = true

#[test]
declaration scope Check_RawAgreements_2:
  output result scope Raw_agreements.RawAgreements
scope Check_RawAgreements_2:
  definition result.agreement_kind equals 2
  definition result.premium_shift equals $1.00
  definition result.contribution_shift equals $0.00
  definition result.base_clause equals false
  definition result.agreed_base equals $0.00
  definition result.recorded_base equals $0.00
  assertion result.void_agreement = true

```
