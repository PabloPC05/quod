> Using Isd_aragon_inheritance_siblings

# W8-AR-06 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling0Zero:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling0Zero:
  definition result.sibling equals true
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State0Zero:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State0Zero:
  definition result.sibling equals false
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling0Below:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling0Below:
  definition result.sibling equals true
  definition result.state_relationship equals -$0.01
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State0Below:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State0Below:
  definition result.sibling equals false
  definition result.state_relationship equals -$0.01
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling0At:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling0At:
  definition result.sibling equals true
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State0At:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State0At:
  definition result.sibling equals false
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling0Above:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling0Above:
  definition result.sibling equals true
  definition result.state_relationship equals $0.01
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State0Above:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State0Above:
  definition result.sibling equals false
  definition result.state_relationship equals $0.01
  assertion result.relationship_reduction = $0.01
  assertion result.relationship_reduction_exact = 0.01

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling15000Zero:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling15000Zero:
  definition result.sibling equals true
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State15000Zero:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State15000Zero:
  definition result.sibling equals false
  definition result.state_relationship equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.relationship_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling15000Below:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling15000Below:
  definition result.sibling equals true
  definition result.state_relationship equals $14,999.99
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State15000Below:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State15000Below:
  definition result.sibling equals false
  definition result.state_relationship equals $14,999.99
  assertion result.relationship_reduction = $14,999.99
  assertion result.relationship_reduction_exact = 14999.99

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling15000At:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling15000At:
  definition result.sibling equals true
  definition result.state_relationship equals $15,000.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State15000At:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State15000At:
  definition result.sibling equals false
  definition result.state_relationship equals $15,000.00
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_Sibling15000Above:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_Sibling15000Above:
  definition result.sibling equals true
  definition result.state_relationship equals $15,000.01
  assertion result.relationship_reduction = $15,000.00
  assertion result.relationship_reduction_exact = 15000.0

#[test]
declaration scope Test_AragonIsdInheritanceSiblings_State15000Above:
  output result scope Isd_aragon_inheritance_siblings.AragonIsdInheritanceSiblings

scope Test_AragonIsdInheritanceSiblings_State15000Above:
  definition result.sibling equals false
  definition result.state_relationship equals $15,000.01
  assertion result.relationship_reduction = $15,000.01
  assertion result.relationship_reduction_exact = 15000.01
```
