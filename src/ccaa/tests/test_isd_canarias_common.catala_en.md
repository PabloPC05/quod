> Using Isd_canarias_common
> Using Isd_state_tariff_and_tax

# W8-CA-01 · Coder · ADR 083 · ISD 2026 · Canarias · Derechos, comunidad matrimonial y equiparaciones

```catala
# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA01_Negative.
declaration scope Reject_CA01_Negative:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Reject_CA01_Negative:
  definition result.right_value equals -$0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $100.00

#[test]
declaration scope Test_CA01_Zero:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_Zero:
  definition result.right_value equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $0.00

#[test]
declaration scope Test_CA01_Cent:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_Cent:
  definition result.right_value equals $0.01
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $0.01

#[test]
declaration scope Test_CA01_Matrimonial0:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_Matrimonial0:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $15.00
  definition result.deductible_debts equals $5.00
  definition result.matrimonial_share equals 0%
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $0.00

#[test]
declaration scope Test_CA01_Matrimonial49_99:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_Matrimonial49_99:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $15.00
  definition result.deductible_debts equals $5.00
  definition result.matrimonial_share equals 49.99%
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $39.99

#[test]
declaration scope Test_CA01_Matrimonial50:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_Matrimonial50:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $15.00
  definition result.deductible_debts equals $5.00
  definition result.matrimonial_share equals 50%
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $40.00

#[test]
declaration scope Test_CA01_Matrimonial50_01:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_Matrimonial50_01:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $15.00
  definition result.deductible_debts equals $5.00
  definition result.matrimonial_share equals 50.01%
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $40.01

#[test]
declaration scope Test_CA01_IndividualLimit:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_IndividualLimit:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.matrimonial_share equals 50%
  definition result.individual_acquisition_value equals $30.00
  assertion result.reduction_base = $30.00

#[test]
declaration scope Test_CA01_DebtsAboveValue:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Test_CA01_DebtsAboveValue:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $110.00
  definition result.matrimonial_share equals 1.0
  definition result.individual_acquisition_value equals $100.00
  assertion result.reduction_base = $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA01_InvalidShare.
declaration scope Reject_CA01_InvalidShare:
  output result scope Isd_canarias_common.IsdCanariasNetRight

scope Reject_CA01_InvalidShare:
  definition result.right_value equals $100.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.matrimonial_share equals 101%
  definition result.individual_acquisition_value equals $100.00

#[test]
declaration scope Test_CA01_Original:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_Original:
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 36
  definition result.proven_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupIII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_CA01_Partner:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_Partner:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 36
  definition result.proven_partner equals true
  definition result.foster_child equals false
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = true
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_CA01_FosterParent:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_FosterParent:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 36
  definition result.proven_partner equals false
  definition result.foster_child equals false
  definition result.foster_parent equals true
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = false
  assertion result.equivalent_adopter = true

#[test]
declaration scope Test_CA01_FosterChild0:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_FosterChild0:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 0
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_CA01_FosterChild20:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_FosterChild20:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 20
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupI
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_CA01_FosterChild21:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_FosterChild21:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 21
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

#[test]
declaration scope Test_CA01_FosterChild22:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Test_CA01_FosterChild22:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 22
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals false
  assertion result.effective_relationship_group = GroupII
  assertion result.equivalent_spouse = false
  assertion result.equivalent_adopted_child = true
  assertion result.equivalent_adopter = false

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA01_InconsistentFoster.
declaration scope Reject_CA01_InconsistentFoster:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Reject_CA01_InconsistentFoster:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 36
  definition result.proven_partner equals false
  definition result.foster_child equals true
  definition result.foster_parent equals true

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA01_InconsistentPartner.
declaration scope Reject_CA01_InconsistentPartner:
  output result scope Isd_canarias_common.IsdCanariasRelationship

scope Reject_CA01_InconsistentPartner:
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 36
  definition result.proven_partner equals true
  definition result.foster_child equals true
  definition result.foster_parent equals false
```
