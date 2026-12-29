> Using Isd_cantabria_relationship
> Using Isd_state_tariff_and_tax

# W8-CB-01 · Pruebas del Coder

```catala
#[test]
declaration scope CB1_Cohabitation0:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Cohabitation0:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope CB1_Cohabitation1:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Cohabitation1:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 1
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope CB1_Cohabitation2:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Cohabitation2:
  definition result.relationship_group equals GroupIV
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
declaration scope CB1_Cohabitation3:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Cohabitation3:
  definition result.relationship_group equals GroupIV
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

```catala
#[test]
declaration scope CB1_Court:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Court:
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
declaration scope CB1_Deed:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Deed:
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
declaration scope CB1_Recognised:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Recognised:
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
declaration scope CB1_NoGuard:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_NoGuard:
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
declaration scope CB1_Gift:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Gift:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope CB1_NoDisability:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_NoDisability:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals false
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupIV
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope CB1_Minor:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Minor:
  definition result.relationship_group equals GroupI
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals false
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupI
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = false
```

```catala
#[test]
declaration scope CB1_Partner:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_Partner:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals false
  definition result.registered_partner_meeting_law equals true
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals false
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = true
```

```catala
#[test]
declaration scope CB1_PartnerGuardian:
  output result scope Isd_cantabria_relationship.IsdCantabriaRelationship

scope CB1_PartnerGuardian:
  definition result.relationship_group equals GroupIV
  definition result.is_inheritance equals true
  definition result.registered_partner_meeting_law equals true
  definition result.deceased_disabled equals true
  definition result.judicial_support_role equals true
  definition result.de_facto_guardian equals true
  definition result.administrative_recognition equals false
  definition result.deed_at_deceased_request equals false
  definition result.cohabitation_years equals 0
  assertion result.effective_relationship_group = GroupII
  assertion result.treated_as_descendant = false
  assertion result.treated_as_spouse = true
```
