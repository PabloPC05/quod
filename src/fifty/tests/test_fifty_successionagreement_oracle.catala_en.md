> Using Fifty_successionagreement

```catala
#[test]
declaration scope OracleFiftySuccessionAgreementCase1:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase1:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $9,259.25

#[test]
declaration scope OracleFiftySuccessionAgreementCase2:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase2:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySuccessionAgreementCase3:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase3:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySuccessionAgreementCase4:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase4:
  definition result.gross_tax equals $12,345.67
  definition result.first_copy equals false
  definition result.post_death_succession_agreement equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySuccessionAgreementCase5:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase5:
  definition result.gross_tax equals $0.00
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySuccessionAgreementCase6:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase6:
  definition result.gross_tax equals $0.01
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftySuccessionAgreementCase7:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase7:
  definition result.gross_tax equals $0.02
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.02

#[test]
declaration scope OracleFiftySuccessionAgreementCase8:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase8:
  definition result.gross_tax equals $0.03
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $0.02

#[test]
declaration scope OracleFiftySuccessionAgreementCase9:
  result scope Fifty_successionagreement.FiftySuccessionAgreement

scope OracleFiftySuccessionAgreementCase9:
  definition result.gross_tax equals $100.00
  definition result.first_copy equals true
  definition result.post_death_succession_agreement equals true
  assertion result.relief_amount = $75.00

```
