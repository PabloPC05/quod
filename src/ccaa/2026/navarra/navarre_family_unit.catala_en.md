> Module Navarre_family_unit

# W2-NA-43 — Unidad familiar y opción por la tributación conjunta (arts. 70, 71 y 72)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/navarra.json`, ticket `W2-NA-43`; artículos: CCAA_NAVARRA 70, CCAA_NAVARRA 71, CCAA_NAVARRA 72). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `fcec7f1b0e3c86157634a456e2bedb857a61b3b940e2125219de5d7dfee649a7`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration NavarreMaritalStatus:
  # Art. 71.1: cónyuges no separados legalmente, pareja estable, y separación legal o
  # ausencia de vínculo matrimonial y de pareja estable.
  -- MarriedNotLegallySeparated
  -- StablePartner
  -- LegallySeparatedOrSingle

declaration enumeration NavarreFamilyUnitType:
  # Art. 71.1.a), b) y c): las tres modalidades de unidad familiar.
  -- SpousesAndChildren
  -- StablePartnerAndChildren
  -- SingleParentAndChildren

declaration scope NavarreFamilyUnit:
  # Art. 71.1: las tres modalidades de unidad familiar; la pareja estable se rige por su
  # legislación específica y la disposición adicional segunda está derogada.
  input marital_status content NavarreMaritalStatus
  input children_minor_or_with_curatorship_count content integer
  input children_living_independently_with_consent content boolean
  input guardianship_or_foster_care_count content integer
  input judicial_custody_count content integer
  # Art. 71.3: la unidad se determina el 31 de diciembre, salvo el supuesto del art. 77.
  input member_death_date content optional of date
  # Art. 70 y 72: la opción por la conjunta alcanza a toda la unidad familiar.
  input joint_filing_elected content boolean
  input all_members_wish_joint_filing content boolean
  output family_unit_type content NavarreFamilyUnitType
  output family_unit_member_count content integer
  output joint_filing_applies content boolean
```
