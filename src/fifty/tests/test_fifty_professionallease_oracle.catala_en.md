> Using Fifty_professionallease

```catala
#[test]
declaration scope OracleFiftyProfessionalLeaseCase1:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase1:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $12,345.67

#[test]
declaration scope OracleFiftyProfessionalLeaseCase2:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase2:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase3:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase3:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase4:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase4:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase5:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase5:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase6:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase6:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase7:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase7:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase8:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase8:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase9:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase9:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase10:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase10:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase11:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase11:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase12:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase12:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase13:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase13:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase14:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase14:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase15:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase15:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase16:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase16:
  definition result.gross_tax equals $12,345.67
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase17:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase17:
  definition result.gross_tax equals $0.00
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00

#[test]
declaration scope OracleFiftyProfessionalLeaseCase18:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase18:
  definition result.gross_tax equals $0.01
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.01

#[test]
declaration scope OracleFiftyProfessionalLeaseCase19:
  result scope Fifty_professionallease.FiftyProfessionalLease

scope OracleFiftyProfessionalLeaseCase19:
  definition result.gross_tax equals $100.00
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $100.00

```
