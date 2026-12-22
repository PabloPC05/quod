> Using Fifty_concession

```catala
#[test]
declaration scope OracleFiftyConcessionCase1:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase1:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $987.65

#[test]
declaration scope OracleFiftyConcessionCase2:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase2:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals false
  assertion result.tax_amount = $987.65

#[test]
declaration scope OracleFiftyConcessionCase3:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase3:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_concession equals false
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyConcessionCase4:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase4:
  definition result.taxable_base equals $12,345.67
  definition result.qualifying_concession equals false
  definition result.subsequent_transfer equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyConcessionCase5:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase5:
  definition result.taxable_base equals $0.00
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyConcessionCase6:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase6:
  definition result.taxable_base equals $0.01
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyConcessionCase7:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase7:
  definition result.taxable_base equals $0.05
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyConcessionCase8:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase8:
  definition result.taxable_base equals $0.06
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyConcessionCase9:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase9:
  definition result.taxable_base equals $0.07
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyConcessionCase10:
  result scope Fifty_concession.FiftyConcession

scope OracleFiftyConcessionCase10:
  definition result.taxable_base equals $100.00
  definition result.qualifying_concession equals true
  definition result.subsequent_transfer equals true
  assertion result.tax_amount = $8.00

```
