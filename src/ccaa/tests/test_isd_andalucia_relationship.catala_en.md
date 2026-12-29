> Using Isd_andalucia_relationship
> Using Isd_state_tariff_and_tax

# W8-AN-01 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN01_Coder_Relationship_OriginalGroupI:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_OriginalGroupI:
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 12
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_OriginalGroupII:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_OriginalGroupII:
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_OriginalGroupIII:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_OriginalGroupIII:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupIII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_OriginalGroupIV:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_OriginalGroupIV:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupIV
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_Child0:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_Child0:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 0
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals true
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_Child20:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_Child20:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 20
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals true
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_Child21:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_Child21:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 21
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals true
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_Child22:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_Child22:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 22
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals true
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8AN01_Coder_Relationship_Guardian:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_Guardian:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = true

#[test]
declaration scope Test_W8AN01_Coder_Relationship_Partner:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_Coder_Relationship_Partner:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.registered_partnership equals true
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = true
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN01_Coder_Relationship_ConflictingRoles:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Reject_W8AN01_Coder_Relationship_ConflictingRoles:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals true
  definition result.foster_parent_or_guardian equals true

declaration scope Reject_W8AN01_Coder_Relationship_PartnerAndGuardian:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Reject_W8AN01_Coder_Relationship_PartnerAndGuardian:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.registered_partnership equals true
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals true

declaration scope Reject_W8AN01_Coder_Relationship_NegativeAge:
  output result scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Reject_W8AN01_Coder_Relationship_NegativeAge:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals -1
  definition result.registered_partnership equals false
  definition result.foster_child_or_adoption_custody equals false
  definition result.foster_parent_or_guardian equals false
```
