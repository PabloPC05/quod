> Module Bizkaia_family_unit
> Using Fiscal_types

# W2-BI-14 — Unidad familiar, tributación conjunta y reducción por tributación conjunta (arts. 73, 98 y 99)

Esqueleto creado por `scripts/wire_wave2.py` con la `catala-metadata` congelada por el Planner
(`docs/wave2_backlog/bizkaia.json`, ticket `W2-BI-14`; artículos: Bizkaia 73, Bizkaia 98, Bizkaia 99). La implementación, el
texto literal del BOE y los tests los escriben el Coder y el Oracle; la `catala-metadata` no se
modifica sin pasar por el Planner.

La `catala-metadata` congelada no lleva sub-scopes: el Coder la pega **completa y sin
cambios** (huella `defbbb57de58c0bd7a7ed278aa957f5f3b90e2f4b32b90f863381f5a771f8cc7`) al implementar el bloque `catala`.

```catala-metadata
declaration enumeration BizkaiaFamilyUnitModality:
  -- MarriedOrRegisteredPartner
  -- SingleParent
  -- ExclusiveCustodyAttributedByGenderViolence
  -- EconomicallyDependentChildren

declaration scope BizkaiaFamilyUnitReduction:
  # Art. 97 y 98: la opción y la modalidad de la unidad familiar son datos del llamador; la
  # determinación se hace a la situación existente a 31 de diciembre (art. 98.3).
  input joint_filing_elected content boolean
  input family_unit_modality content BizkaiaFamilyUnitModality
  input declaration_date content date
  # Art. 98.1.D: anualidades por alimentos percibidas por descendiente y mes.
  input monthly_alimony_per_descendant content money
  input exclusive_custody content boolean
  input maintenance_borne_exclusively_by_one_parent content boolean
  internal monthly_alimony_threshold_met content boolean
  output joint_filing_reduction content money
  output member_of_a_single_family_unit content boolean

declaration scope BizkaiaJointFilingLimits:
  # Art. 99.2 y letras d) y e): los límites que no se multiplican y los que se duplican.
  input joint_filing_elected content boolean
  input taxpayer_age content integer
  input tax_base content money
  output age_deduction_income_limit content money
  output housing_acquisition_annual_limit content money
  output housing_acquisition_lifetime_limit content money
```
