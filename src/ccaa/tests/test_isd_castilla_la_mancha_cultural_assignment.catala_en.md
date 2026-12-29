> Using Isd_castilla_la_mancha_cultural_assignment

# W8-CM-01 · Pruebas del Coder

```catala
#[test]
declaration scope CoderCM1Years5Before:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years5Before:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 4.99726
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1Years5Exact:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years5Exact:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 5.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1Years5After:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years5After:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 5.00274
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $50.00
```

```catala
#[test]
declaration scope CoderCM1Years10Before:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years10Before:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 9.99726
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $50.00
```

```catala
#[test]
declaration scope CoderCM1Years10Exact:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years10Exact:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $50.00
```

```catala
#[test]
declaration scope CoderCM1Years10After:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years10After:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 10.00274
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $75.00
```

```catala
#[test]
declaration scope CoderCM1Years20Before:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years20Before:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 19.99726
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $75.00
```

```catala
#[test]
declaration scope CoderCM1Years20Exact:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years20Exact:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 20.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $75.00
```

```catala
#[test]
declaration scope CoderCM1Years20After:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Years20After:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 20.00274
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $95.00
```

```catala
#[test]
declaration scope CoderCM1Value0Below:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Value0Below:
  definition result.cultural_assets_value equals -$0.01
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals true
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1Value0Exact:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Value0Exact:
  definition result.cultural_assets_value equals $0.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals true
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1Value0Above:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Value0Above:
  definition result.cultural_assets_value equals $0.01
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals true
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.01
```

```catala
#[test]
declaration scope CoderCM1MissingCatalogued_Asset:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1MissingCatalogued_Asset:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals false
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1MissingEligible_Free_Cultural_Assignment:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1MissingEligible_Free_Cultural_Assignment:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals false
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1MissingClaimed_In_Return:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1MissingClaimed_In_Return:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals false
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1MissingProof_Within_Two_Years:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1MissingProof_Within_Two_Years:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals false
  definition result.assignment_years equals 21.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals false
  assertion result.cultural_reduction = $0.00
```

```catala
#[test]
declaration scope CoderCM1Permanent:
  output result scope Isd_castilla_la_mancha_cultural_assignment.IsdCastillaLaManchaCulturalAssignment

scope CoderCM1Permanent:
  definition result.cultural_assets_value equals $100.00
  definition result.catalogued_asset equals true
  definition result.eligible_free_cultural_assignment equals true
  definition result.permanent_assignment equals true
  definition result.assignment_years equals 0.0
  definition result.claimed_in_return equals true
  definition result.proof_within_two_years equals true
  assertion result.cultural_reduction = $100.00
```
