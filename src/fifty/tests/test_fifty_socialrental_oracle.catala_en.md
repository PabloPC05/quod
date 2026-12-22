> Using Fifty_socialrental

```catala
#[test]
declaration scope OracleFiftySocialRentalCase1:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase1:
  definition result.gross_tax equals $12,345.67
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $12,222.21

#[test]
declaration scope OracleFiftySocialRentalCase2:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase2:
  definition result.gross_tax equals $12,345.67
  definition result.lease equals true
  definition result.public_social_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySocialRentalCase3:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase3:
  definition result.gross_tax equals $12,345.67
  definition result.lease equals false
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySocialRentalCase4:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase4:
  definition result.gross_tax equals $12,345.67
  definition result.lease equals false
  definition result.public_social_housing equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySocialRentalCase5:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase5:
  definition result.gross_tax equals $0.00
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftySocialRentalCase6:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase6:
  definition result.gross_tax equals $0.01
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftySocialRentalCase7:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase7:
  definition result.gross_tax equals $0.49
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.49

#[test]
declaration scope OracleFiftySocialRentalCase8:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase8:
  definition result.gross_tax equals $0.50
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftySocialRentalCase9:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase9:
  definition result.gross_tax equals $0.51
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $0.50

#[test]
declaration scope OracleFiftySocialRentalCase10:
  result scope Fifty_socialrental.FiftySocialRental

scope OracleFiftySocialRentalCase10:
  definition result.gross_tax equals $100.00
  definition result.lease equals true
  definition result.public_social_housing equals true
  assertion result.relief_amount = $99.00

```
