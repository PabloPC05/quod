> Using Aragon_housing_assignment

# Pruebas de CCAA_ARAGON:2026:art-121-8

```catala
#[test]
declaration scope Test_AragonHousingAssignment_1:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_1:
  definition result.third_party_assignment equals true
  definition result.protected_housing equals true
  definition result.under_construction equals true
  definition result.before_final_classification equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = true
  assertion result.relief = $1,000.00

#[test]
declaration scope Test_AragonHousingAssignment_2:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_2:
  definition result.third_party_assignment equals false
  definition result.protected_housing equals true
  definition result.under_construction equals true
  definition result.before_final_classification equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AragonHousingAssignment_3:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_3:
  definition result.third_party_assignment equals true
  definition result.protected_housing equals false
  definition result.under_construction equals true
  definition result.before_final_classification equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AragonHousingAssignment_4:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_4:
  definition result.third_party_assignment equals true
  definition result.protected_housing equals true
  definition result.under_construction equals false
  definition result.before_final_classification equals true
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AragonHousingAssignment_5:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_5:
  definition result.third_party_assignment equals true
  definition result.protected_housing equals true
  definition result.under_construction equals true
  definition result.before_final_classification equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AragonHousingAssignment_6:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_6:
  definition result.third_party_assignment equals false
  definition result.protected_housing equals false
  definition result.under_construction equals false
  definition result.before_final_classification equals false
  definition result.tax_charge equals $1,000.00
  assertion result.applicable = false
  assertion result.relief = $0.00

#[test]
declaration scope Test_AragonHousingAssignment_7:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_7:
  definition result.third_party_assignment equals true
  definition result.protected_housing equals true
  definition result.under_construction equals true
  definition result.before_final_classification equals true
  definition result.tax_charge equals $0.00
  assertion result.applicable = true
  assertion result.relief = $0.00

#[test]
declaration scope Test_AragonHousingAssignment_8:
  output result scope Aragon_housing_assignment.AragonHousingAssignment

scope Test_AragonHousingAssignment_8:
  definition result.third_party_assignment equals true
  definition result.protected_housing equals true
  definition result.under_construction equals true
  definition result.before_final_classification equals true
  definition result.tax_charge equals $2,000.00
  assertion result.applicable = true
  assertion result.relief = $2,000.00
```
