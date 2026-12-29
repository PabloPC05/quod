> Using Isd_murcia_relationship
> Using Isd_state_tariff_and_tax

# W8-MU-01 · Oracle ciego · ISD 2026 · Región de Murcia · equiparación a cónyuge

Fuentes fijadas en `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:819-829`, `sources/ccaa/2026/murcia/BOE-A-2011-10542.md:981-991`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

El registro UE o EEE por sí solo cambia el grupo en la donación. La acreditación autonómica opera en ambas vías.

```catala
#[test]
declaration scope Test_W8MU01_InheritanceRegional_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_InheritanceRegional_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8MU01_InheritanceEuropean_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_InheritanceEuropean_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8MU01_InheritanceBoth_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_InheritanceBoth_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8MU01_InheritanceNeither_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_InheritanceNeither_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8MU01_DonationRegional_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_DonationRegional_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8MU01_DonationEuropean_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_DonationEuropean_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8MU01_DonationBoth_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_DonationBoth_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.regional_partner equals true
  definition result.eu_or_eea_registration equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8MU01_DonationNeither_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_DonationNeither_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8MU01_UnchangedGroupTwo_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_UnchangedGroupTwo_Oracle:
  definition result.relationship_group equals GroupII
  definition result.is_inheritance equals true
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8MU01_UnchangedGroupThree_Oracle:
  output result scope Isd_murcia_relationship.IsdMurciaRelationship

scope Test_W8MU01_UnchangedGroupThree_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals false
  definition result.regional_partner equals false
  definition result.eu_or_eea_registration equals false
  assertion result.effective_relationship_group = GroupIII
  assertion result.treated_as_spouse = false
```
