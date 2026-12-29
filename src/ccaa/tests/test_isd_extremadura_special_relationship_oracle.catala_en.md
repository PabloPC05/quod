> Using Isd_extremadura_special_relationship
> Using Isd_state_tariff_and_tax

# W8-EX-02 · ISD 2026 · Extremadura · Sucesiones · especial vinculación · Oracle

Arts. 20 bis a 20 quater y ADR 084 §3. La vinculación exige un supuesto personal y registro o solicitud eficaz fuera de I y II. Los casos de convivencia presuponen un máximo de cuatro convivientes, dato externo a la interfaz.

```catala
#[test]
declaration scope Test_W8EX02_Cohabitation0_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_Cohabitation0_Oracle:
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
declaration scope Test_W8EX02_Cohabitation2_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_Cohabitation2_Oracle:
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
declaration scope Test_W8EX02_Cohabitation3_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_Cohabitation3_Oracle:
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
declaration scope Test_W8EX02_Cohabitation4_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_Cohabitation4_Oracle:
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
declaration scope Test_W8EX02_DomesticService_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_DomesticService_Oracle:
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
declaration scope Test_W8EX02_Nephew_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_Nephew_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals false
  definition result.nephew_or_niece equals true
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
declaration scope Test_W8EX02_WithDescendants_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_WithDescendants_Oracle:
  definition result.relationship_group equals GroupIII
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
declaration scope Test_W8EX02_Unregistered_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_Unregistered_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals true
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

```catala
#[test]
declaration scope Test_W8EX02_EffectiveApplication_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_EffectiveApplication_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.partner_descendant equals false
  definition result.ancestor_partner equals true
  definition result.nephew_or_niece equals false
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
declaration scope Test_W8EX02_GroupI_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_GroupI_Oracle:
  definition result.relationship_group equals GroupI
  definition result.partner_descendant equals true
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
declaration scope Test_W8EX02_GroupII_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_GroupII_Oracle:
  definition result.relationship_group equals GroupII
  definition result.partner_descendant equals true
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
declaration scope Test_W8EX02_August4_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_August4_Oracle:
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
  assertion result.version_applicable = false
```

```catala
#[test]
declaration scope Test_W8EX02_August5_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_August5_Oracle:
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
declaration scope Test_W8EX02_August6_Oracle:
  output result scope Isd_extremadura_special_relationship.ExtremaduraIsdSpecialRelationship

scope Test_W8EX02_August6_Oracle:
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
