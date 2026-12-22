> Using Fifty_publicpolicy

```catala
#[test]
declaration scope OracleFiftyPublicPolicyCase1:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase1:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyPublicPolicyCase2:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase2:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase3:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase3:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals false
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase4:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase4:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals false
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase5:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase5:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals false
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase6:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase6:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals false
  definition result.public_policy equals true
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase7:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase7:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals false
  definition result.public_policy equals false
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase8:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase8:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals true
  definition result.public_company equals false
  definition result.public_policy equals false
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase9:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase9:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase10:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase10:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase11:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase11:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals true
  definition result.public_policy equals false
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase12:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase12:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals true
  definition result.public_policy equals false
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase13:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase13:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals false
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase14:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase14:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals false
  definition result.public_policy equals true
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase15:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase15:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals false
  definition result.public_policy equals false
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase16:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase16:
  definition result.gross_tax equals $12,345.67
  definition result.notarial_deed equals false
  definition result.public_company equals false
  definition result.public_policy equals false
  definition result.certificate equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase17:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase17:
  definition result.gross_tax equals $0.00
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyPublicPolicyCase18:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase18:
  definition result.gross_tax equals $0.01
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyPublicPolicyCase19:
  result scope Fifty_publicpolicy.FiftyPublicPolicy

scope OracleFiftyPublicPolicyCase19:
  definition result.gross_tax equals $100.00
  definition result.notarial_deed equals true
  definition result.public_company equals true
  definition result.public_policy equals true
  definition result.certificate equals true
  assertion result.relief_amount = $100.00

```
