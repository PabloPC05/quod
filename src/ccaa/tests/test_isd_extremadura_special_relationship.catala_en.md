> Using Isd_extremadura_special_relationship
> Using Isd_state_tariff_and_tax

# W8-EX-02 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipAugust4:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipAugust4:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals true
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-04|
  assertion result.special_relationship = false
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipAugust5:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipAugust5:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals true
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-05|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipAugust6:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipAugust6:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals true
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-06|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipYears0:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipYears0:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipYears2:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipYears2:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 2
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipYears3:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipYears3:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 3
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipYears4:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipYears4:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 4
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipGroupI:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipGroupI:
  definition result.relationship_group equals GroupI
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals true
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipGroupII:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipGroupII:
  definition result.relationship_group equals GroupII
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals true
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipGroupIII:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipGroupIII:
  definition result.relationship_group equals GroupIII
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals true
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipGroupIV:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipGroupIV:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals true
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipDomestic:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipDomestic:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 3
  definition result.domestic_service_link equals true
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipNephew:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipNephew:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals true
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals false
  definition result.application_effective equals true
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = true
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipWithChildren:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipWithChildren:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals true
  definition result.direct_descendants equals true
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals true
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```

```catala
#[test]
declaration scope TestExtremaduraIsdSpecialRelationshipNoRegistration:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope TestExtremaduraIsdSpecialRelationshipNoRegistration:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals true
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals false
  definition result.direct_descendants equals false
  definition result.cohabitation_years equals 0
  definition result.domestic_service_link equals false
  definition result.registered equals false
  definition result.application_effective equals false
  definition result.accrual_date equals |2026-08-31|
  assertion result.special_relationship = false
  assertion result.version_applicable = true
```
