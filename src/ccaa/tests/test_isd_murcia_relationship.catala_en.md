> Using Isd_murcia_relationship
> Using Isd_state_tariff_and_tax

# W8-MU-01 · Pruebas del Coder

```catala
#[test]
declaration scope MU1_EstatePartner:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope MU1_EstatePartner:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope MU1_GiftPartner:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope MU1_GiftPartner:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals false
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope MU1_EstateEea:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope MU1_EstateEea:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupIII
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope MU1_GiftEea:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope MU1_GiftEea:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals false
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope MU1_Both:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope MU1_Both:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals false
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope MU1_Civil:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope MU1_Civil:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals false
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupIII
  assertion result.treated_as_spouse = false
```
