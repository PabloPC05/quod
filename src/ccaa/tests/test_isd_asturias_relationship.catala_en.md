> Using Isd_asturias_relationship
> Using Isd_state_tariff_and_tax

# W8-AS-01 · Pruebas del Coder

## IsdAsturiasRelationship

```catala
#[test]
declaration scope As01OriginalGroupI:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01OriginalGroupI:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.stable_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01OriginalGroupII:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01OriginalGroupII:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 20
  definition result.stable_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01OriginalGroupIII:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01OriginalGroupIII:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 20
  definition result.stable_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupIII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01OriginalGroupIV:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01OriginalGroupIV:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 20
  definition result.stable_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupIV
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01FosterChild0:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01FosterChild0:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 0
  definition result.stable_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01FosterChild20:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01FosterChild20:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 20
  definition result.stable_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01FosterChild21:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01FosterChild21:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 21
  definition result.stable_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01FosterChild22:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01FosterChild22:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 22
  definition result.stable_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01Partner:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01Partner:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.stable_partner equals true
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = true
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```

```catala
#[test]
declaration scope As01FosterParent:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01FosterParent:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.stable_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = true
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As01RejectContradictoryFamily`.

```catala
declaration scope As01RejectContradictoryFamily:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope As01RejectContradictoryFamily:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.stable_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals true
```
