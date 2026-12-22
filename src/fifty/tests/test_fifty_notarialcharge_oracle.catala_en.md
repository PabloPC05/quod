> Using Fifty_notarialcharge

```catala
#[test]
declaration scope OracleFiftyNotarialChargeCase1:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase1:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $185.19

#[test]
declaration scope OracleFiftyNotarialChargeCase2:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase2:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase3:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase3:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals false
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase4:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase4:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals false
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase5:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase5:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals false
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase6:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase6:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals false
  definition result.registrable equals true
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase7:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase7:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals false
  definition result.registrable equals false
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase8:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase8:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals true
  definition result.valuable_object equals false
  definition result.registrable equals false
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase9:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase9:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase10:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase10:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase11:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase11:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals true
  definition result.registrable equals false
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase12:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase12:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals true
  definition result.registrable equals false
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase13:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase13:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals false
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase14:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase14:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals false
  definition result.registrable equals true
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase15:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase15:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals false
  definition result.registrable equals false
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase16:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase16:
  definition result.taxable_base equals $12,345.67
  definition result.first_copy equals false
  definition result.valuable_object equals false
  definition result.registrable equals false
  definition result.outside_other_taxes equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase17:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase17:
  definition result.taxable_base equals $0.00
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase18:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase18:
  definition result.taxable_base equals $0.01
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNotarialChargeCase19:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase19:
  definition result.taxable_base equals $0.99
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyNotarialChargeCase20:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase20:
  definition result.taxable_base equals $1.00
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyNotarialChargeCase21:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase21:
  definition result.taxable_base equals $1.01
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $0.02

#[test]
declaration scope OracleFiftyNotarialChargeCase22:
  result scope Fifty_notarialcharge.FiftyNotarialCharge

scope OracleFiftyNotarialChargeCase22:
  definition result.taxable_base equals $100.00
  definition result.first_copy equals true
  definition result.valuable_object equals true
  definition result.registrable equals true
  definition result.outside_other_taxes equals true
  assertion result.tax_amount = $1.50

```
