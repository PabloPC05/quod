> Using Isd_asturias_relationship
> Using Isd_state_tariff_and_tax

# W8-AS-01 · ISD 2026 · Principado de Asturias · Equiparaciones

Oracle independiente. BOE-A-2015-945, 24. ADR 083 §§1, 2 y 4.

La pareja estable y el acogedor pasan al grupo II. El acogido pasa del I al II al cumplir 21 años y la tarifa conserva el grupo de origen.

## Artículo 24 · vínculo, sentido del acogimiento y edad

```catala
#[test]
declaration scope Test_W8AS01_OriginalGroupI_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_OriginalGroupI_Oracle:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 14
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
declaration scope Test_W8AS01_OriginalGroupII_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_OriginalGroupII_Oracle:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 28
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
declaration scope Test_W8AS01_OriginalGroupIII_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_OriginalGroupIII_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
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
declaration scope Test_W8AS01_OriginalGroupIV_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_OriginalGroupIV_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 52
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
declaration scope Test_W8AS01_Partner_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_Partner_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 30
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
declaration scope Test_W8AS01_FosterParent_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_FosterParent_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 54
  definition result.stable_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = true
```

```catala
#[test]
declaration scope Test_W8AS01_FosterChild0_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_FosterChild0_Oracle:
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
declaration scope Test_W8AS01_FosterChild20_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_FosterChild20_Oracle:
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
declaration scope Test_W8AS01_FosterChild21_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_FosterChild21_Oracle:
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
declaration scope Test_W8AS01_FosterChild22_Oracle:
  output result scope Isd_asturias_relationship.IsdAsturiasRelationship

scope Test_W8AS01_FosterChild22_Oracle:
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
