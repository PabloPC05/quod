> Using Isd_canarias_common
> Using Isd_state_tariff_and_tax

# W8-CA-01 · Oracle · Derechos, comunidad matrimonial y equiparaciones

BOC-j-2009-90008, arts. 24 bis, 41. ADR 083, §§ 1, 2 y 7.

Sobre 1.200 € se descuentan 80 € de cargas y 120 € de deudas. La mitad del neto son 500 €, con el límite de lo adquirido. El acogido pasa del grupo I al II al cumplir 21 años.

## Neto del derecho y cuota de la comunidad matrimonial

```catala
#[test]
declaration scope Test_W8_CA_01_Zero_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_Zero_Oracle:
  definition result.right_value equals $1,200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 0.0
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $0.00

#[test]
declaration scope Test_W8_CA_01_BelowHalf_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_BelowHalf_Oracle:
  definition result.right_value equals $1,200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 0.4999
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $499.90

#[test]
declaration scope Test_W8_CA_01_Half_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_Half_Oracle:
  definition result.right_value equals $1,200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 0.5
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $500.00

#[test]
declaration scope Test_W8_CA_01_AboveHalf_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_AboveHalf_Oracle:
  definition result.right_value equals $1,200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 0.5001
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $500.10

#[test]
declaration scope Test_W8_CA_01_Private_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_Private_Oracle:
  definition result.right_value equals $1,200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $1,000.00

#[test]
declaration scope Test_W8_CA_01_IndividualLimit_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_IndividualLimit_Oracle:
  definition result.right_value equals $1,200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 0.5
  definition result.individual_acquisition_value equals $300.00
  assertion result.reduction_base = $300.00

#[test]
declaration scope Test_W8_CA_01_ChargesExhaustRight_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_ChargesExhaustRight_Oracle:
  definition result.right_value equals $200.00
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 0.5
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $0.00

#[test]
declaration scope Test_W8_CA_01_OneCent_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_OneCent_Oracle:
  definition result.right_value equals $200.01
  definition result.deductible_charges equals $80.00
  definition result.deductible_debts equals $120.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $1,200.00
  assertion result.reduction_base = $0.01

# Rectificación de −0,01 € antes de valorar el derecho privativo.
#[test]
declaration scope Test_W8_CA_01_AdjustedRight_Oracle:
  output result scope Isd_canarias_common.IsdCanariasNetRight
scope Test_W8_CA_01_AdjustedRight_Oracle:
  definition result.right_value equals ($0.02 + (-$0.01))
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $0.01
  assertion result.reduction_base = $0.01
```

## Pareja acreditada y sentidos del acogimiento

```catala
#[test]
declaration scope Test_W8_CA_01_Unproven_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_Unproven_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 40
  definition result.proven_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8_CA_01_Partner_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_Partner_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 40
  definition result.proven_partner equals true
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.equivalent_spouse = true
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8_CA_01_FosterParent_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_FosterParent_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 40
  definition result.proven_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals true
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = true

#[test]
declaration scope Test_W8_CA_01_FosterChild0_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_FosterChild0_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 0
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8_CA_01_FosterChild20_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_FosterChild20_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 20
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8_CA_01_FosterChild21_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_FosterChild21_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 21
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8_CA_01_FosterChild22_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_FosterChild22_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 22
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_W8_CA_01_OriginalGroup_Oracle:
  output result scope Isd_canarias_common.IsdCanariasRelationship
scope Test_W8_CA_01_OriginalGroup_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 40
  definition result.proven_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false
```
