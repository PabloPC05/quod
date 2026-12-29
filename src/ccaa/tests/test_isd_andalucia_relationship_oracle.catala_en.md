> Using Isd_andalucia_relationship
> Using Isd_state_tariff_and_tax

# W8-AN-01 · Oracle · Equiparaciones

Ley 5/2021, art. 26 y ADR 083 §3. La edad separa los grupos de descendientes.
La pareja y quien acoge quedan en el grupo II.

```catala
#[test]
declaration scope Test_W8AN01_FosterChild_Oracle:
  newborn scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  under scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  birthday scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  over scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_FosterChild_Oracle:
  definition newborn.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition newborn.completed_age equals 0
  definition newborn.registered_partnership equals false
  definition newborn.foster_child_or_adoption_custody equals true
  definition newborn.foster_parent_or_guardian equals false
  assertion newborn.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion newborn.equivalent_spouse = false
  assertion newborn.equivalent_adopted_child = true
  assertion newborn.equivalent_adopter = false

  definition under.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition under.completed_age equals 20
  definition under.registered_partnership equals false
  definition under.foster_child_or_adoption_custody equals true
  definition under.foster_parent_or_guardian equals false
  assertion under.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion under.equivalent_spouse = false
  assertion under.equivalent_adopted_child = true
  assertion under.equivalent_adopter = false

  definition birthday.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition birthday.completed_age equals 21
  definition birthday.registered_partnership equals false
  definition birthday.foster_child_or_adoption_custody equals true
  definition birthday.foster_parent_or_guardian equals false
  assertion birthday.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion birthday.equivalent_spouse = false
  assertion birthday.equivalent_adopted_child = true
  assertion birthday.equivalent_adopter = false

  definition over.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition over.completed_age equals 22
  definition over.registered_partnership equals false
  definition over.foster_child_or_adoption_custody equals true
  definition over.foster_parent_or_guardian equals false
  assertion over.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion over.equivalent_spouse = false
  assertion over.equivalent_adopted_child = true
  assertion over.equivalent_adopter = false
```

```catala
#[test]
declaration scope Test_W8AN01_OtherRelationships_Oracle:
  partner scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  guardian scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  unregistered scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  collateral scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  child scope Isd_andalucia_relationship.IsdAndaluciaRelationship
  spouse scope Isd_andalucia_relationship.IsdAndaluciaRelationship

scope Test_W8AN01_OtherRelationships_Oracle:
  definition partner.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition partner.completed_age equals 45
  definition partner.registered_partnership equals true
  definition partner.foster_child_or_adoption_custody equals false
  definition partner.foster_parent_or_guardian equals false
  assertion partner.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion partner.equivalent_spouse = true
  assertion partner.equivalent_adopted_child = false
  assertion partner.equivalent_adopter = false

  definition guardian.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition guardian.completed_age equals 40
  definition guardian.registered_partnership equals false
  definition guardian.foster_child_or_adoption_custody equals false
  definition guardian.foster_parent_or_guardian equals true
  assertion guardian.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion guardian.equivalent_spouse = false
  assertion guardian.equivalent_adopted_child = false
  assertion guardian.equivalent_adopter = true

  definition unregistered.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition unregistered.completed_age equals 45
  definition unregistered.registered_partnership equals false
  definition unregistered.foster_child_or_adoption_custody equals false
  definition unregistered.foster_parent_or_guardian equals false
  assertion unregistered.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion unregistered.equivalent_spouse = false
  assertion unregistered.equivalent_adopted_child = false
  assertion unregistered.equivalent_adopter = false

  definition collateral.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition collateral.completed_age equals 20
  definition collateral.registered_partnership equals false
  definition collateral.foster_child_or_adoption_custody equals false
  definition collateral.foster_parent_or_guardian equals false
  assertion collateral.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion collateral.equivalent_spouse = false
  assertion collateral.equivalent_adopted_child = false
  assertion collateral.equivalent_adopter = false

  definition child.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition child.completed_age equals 20
  definition child.registered_partnership equals false
  definition child.foster_child_or_adoption_custody equals false
  definition child.foster_parent_or_guardian equals false
  assertion child.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion child.equivalent_spouse = false
  assertion child.equivalent_adopted_child = false
  assertion child.equivalent_adopter = false

  definition spouse.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition spouse.completed_age equals 33
  definition spouse.registered_partnership equals false
  definition spouse.foster_child_or_adoption_custody equals false
  definition spouse.foster_parent_or_guardian equals false
  assertion spouse.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion spouse.equivalent_spouse = false
  assertion spouse.equivalent_adopted_child = false
  assertion spouse.equivalent_adopter = false
```
