> Using Fifty_professionallease

```catala
#[test]
declaration scope Test_FiftyProfessionalLease_0:
  output result scope Fifty_professionallease.FiftyProfessionalLease
scope Test_FiftyProfessionalLease_0:
  definition result.gross_tax equals $0.00
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.00
```

```catala
#[test]
declaration scope Test_FiftyProfessionalLease_1:
  output result scope Fifty_professionallease.FiftyProfessionalLease
scope Test_FiftyProfessionalLease_1:
  definition result.gross_tax equals $0.01
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $0.01
```

```catala
#[test]
declaration scope Test_FiftyProfessionalLease_2:
  output result scope Fifty_professionallease.FiftyProfessionalLease
scope Test_FiftyProfessionalLease_2:
  definition result.gross_tax equals $100.50
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $100.50
```

```catala
#[test]
declaration scope Test_FiftyProfessionalLease_3:
  output result scope Fifty_professionallease.FiftyProfessionalLease
scope Test_FiftyProfessionalLease_3:
  definition result.gross_tax equals $1,234.56
  definition result.qualifying_rural_lease equals true
  definition result.professional_farmer equals true
  definition result.local_tax_residence equals true
  definition result.farm_assignment equals true
  assertion result.relief_amount = $1,234.56
```

```catala
#[test]
declaration scope Test_FiftyProfessionalLease_4:
  output result scope Fifty_professionallease.FiftyProfessionalLease
scope Test_FiftyProfessionalLease_4:
  definition result.gross_tax equals $100.00
  definition result.qualifying_rural_lease equals false
  definition result.professional_farmer equals false
  definition result.local_tax_residence equals false
  definition result.farm_assignment equals false
  assertion result.relief_amount = $0.00
```
