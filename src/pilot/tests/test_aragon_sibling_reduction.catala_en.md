> Using Aragon_sibling_reduction

# Pruebas de CCAA_ARAGON:2026:art-131-9

```catala
#[test]
declaration scope Test_AragonSiblingReduction_1:
  output result scope Aragon_sibling_reduction.AragonSiblingReduction

scope Test_AragonSiblingReduction_1:
  definition result.sibling equals true
  definition result.inheritance equals true
  assertion result.applicable = true
  assertion result.reduction_amount = $15,000.00

#[test]
declaration scope Test_AragonSiblingReduction_2:
  output result scope Aragon_sibling_reduction.AragonSiblingReduction

scope Test_AragonSiblingReduction_2:
  definition result.sibling equals true
  definition result.inheritance equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_AragonSiblingReduction_3:
  output result scope Aragon_sibling_reduction.AragonSiblingReduction

scope Test_AragonSiblingReduction_3:
  definition result.sibling equals false
  definition result.inheritance equals true
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00

#[test]
declaration scope Test_AragonSiblingReduction_4:
  output result scope Aragon_sibling_reduction.AragonSiblingReduction

scope Test_AragonSiblingReduction_4:
  definition result.sibling equals false
  definition result.inheritance equals false
  assertion result.applicable = false
  assertion result.reduction_amount = $0.00
```
