> Using Isd_cantabria_relationship
> Using Isd_state_tariff_and_tax

# W8-CB-01 · Oracle ciego · ISD 2026 · Cantabria · equiparaciones

Fuentes fijadas en `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:607-621`, `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:733-733`, `sources/ccaa/2026/cantabria/BOCT-c-2008-90028.md:787-787`.
Contrato de `isd_ccaa_tanda1.json` y ADR 082.

La guarda de hecho exige una de las vías de prueba del art. 5.A.1. La pareja inscrita se contrasta por separado en ambas modalidades.

La DA 2 figura en la línea 1699 de la misma fuente. Los años de convivencia son completos e inmediatamente anteriores al fallecimiento.

```catala
#[test]
declaration scope Test_W8CB01_InheritancePartner_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_InheritancePartner_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals true
  definition result.deceased_disabled equals false
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8CB01_GiftPartner_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_GiftPartner_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.registered_partner_meeting_law equals true
  definition result.deceased_disabled equals false
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope Test_W8CB01_NoEvidence_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_NoEvidence_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_Court_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_Court_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = true
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_NoDisability_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_NoDisability_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals false
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_OutsideInheritance_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_OutsideInheritance_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_AlreadyGroupOne_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_AlreadyGroupOne_Oracle:
  definition result.relationship_group equals GroupI
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupI
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_AlreadyGroupTwo_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_AlreadyGroupTwo_Oracle:
  definition result.relationship_group equals GroupII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_CourtGroupFour_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_CourtGroupFour_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = true
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_CohabitationAlone_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_CohabitationAlone_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals false
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 2
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_AdministrativeRecognition_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_AdministrativeRecognition_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals true
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = true
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_NotarialDeed_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_NotarialDeed_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals true
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = true
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_GuardianYears0_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_GuardianYears0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_GuardianYears1_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_GuardianYears1_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 1
  assertion result.effective_relationship_group = GroupIII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_GuardianYears2_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_GuardianYears2_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 2
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = true
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope Test_W8CB01_GuardianYears3_Oracle:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope Test_W8CB01_GuardianYears3_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 3
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = true
  assertion result.treated_as_spouse = false
```
