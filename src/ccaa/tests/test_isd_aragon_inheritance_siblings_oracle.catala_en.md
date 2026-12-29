> Using Isd_aragon_inheritance_siblings

# W8-AR-06 · ISD 2026 · Aragón · Sucesiones · hermanos · Oracle

El art. 131-9 fija en 15.000 € el parentesco de hermanos. Se contrasta la sustitución a ambos lados de esa cifra y la conservación del importe estatal en los demás casos.

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsSiblingNegative_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsSiblingNegative_Oracle:
  definition result.sibling equals true
  definition result.state_relationship equals -$0.01
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsSiblingZero_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsSiblingZero_Oracle:
  definition result.sibling equals true
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsStateZero_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsStateZero_Oracle:
  definition result.sibling equals false
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsSiblingCent_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsSiblingCent_Oracle:
  definition result.sibling equals true
  definition result.state_relationship equals $0.01
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsStateCent_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsStateCent_Oracle:
  definition result.sibling equals false
  definition result.state_relationship equals $0.01
  assertion result.relationship_reduction = $0.01
  assertion result.relationship_reduction_exact = 0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsSiblingBelow_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsSiblingBelow_Oracle:
  definition result.sibling equals true
  definition result.state_relationship equals $14,999.99
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsStateBelow_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsStateBelow_Oracle:
  definition result.sibling equals false
  definition result.state_relationship equals $14,999.99
  assertion result.relationship_reduction = $14,999.99
  assertion result.relationship_reduction_exact = 14999.99
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsSiblingLimit_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsSiblingLimit_Oracle:
  definition result.sibling equals true
  definition result.state_relationship equals $15,000.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsStateLimit_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsStateLimit_Oracle:
  definition result.sibling equals false
  definition result.state_relationship equals $15,000.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsSiblingAbove_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsSiblingAbove_Oracle:
  definition result.sibling equals true
  definition result.state_relationship equals $15,000.01
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblingsStateAbove_Oracle:
  result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblingsStateAbove_Oracle:
  definition result.sibling equals false
  definition result.state_relationship equals $15,000.01
  assertion result.relationship_reduction = $15,000.01
  assertion result.relationship_reduction_exact = 15000.01
```
