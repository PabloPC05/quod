> Using Isd_canarias_inheritance_personal
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CA-02 · Oracle · Sucesiones · parentesco, discapacidad o edad

BOC-j-2009-90008, arts. 20, 20 bis, 20 ter. ADR 083, §§ 1, 2 y 7.

En el grupo I la base positiva limita la reducción. En los demás grupos se prueban las cuantías fijas. El parentesco queda fuera de la elección entre edad y discapacidad. Los cortes del 33 % y el 65 % llegan clasificados por DisabilityLevel.

## Grupo I y transición al II

```catala
#[test]
declaration scope Test_W8_CA_02_Age0_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age0_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age9_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age9_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age10_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age10_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age11_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age11_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 11
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age14_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age14_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 14
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age15_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age15_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age16_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age16_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age17_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age17_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 17
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age18_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age18_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age19_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age19_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 19
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age20_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age20_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age21_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age21_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Age22_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Age22_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Negative_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 8
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Zero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 8
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Cent_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 8
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.01
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit138650Zero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit138650Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit138650Below_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit138650Below_Oracle:
  definition result.taxable_base equals $138,649.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,649.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit138650Exact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit138650Exact_Oracle:
  definition result.taxable_base equals $138,650.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit138650Above_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit138650Above_Oracle:
  definition result.taxable_base equals $138,650.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit92150Zero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit92150Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit92150Below_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit92150Below_Oracle:
  definition result.taxable_base equals $92,149.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,149.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit92150Exact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit92150Exact_Oracle:
  definition result.taxable_base equals $92,150.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit92150Above_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit92150Above_Oracle:
  definition result.taxable_base equals $92,150.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit57650Zero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit57650Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit57650Below_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit57650Below_Oracle:
  definition result.taxable_base equals $57,649.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,649.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit57650Exact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit57650Exact_Oracle:
  definition result.taxable_base equals $57,650.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit57650Above_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit57650Above_Oracle:
  definition result.taxable_base equals $57,650.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit40400Zero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit40400Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit40400Below_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit40400Below_Oracle:
  definition result.taxable_base equals $40,399.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,399.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit40400Exact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit40400Exact_Oracle:
  definition result.taxable_base equals $40,400.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_Limit40400Above_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_Limit40400Above_Oracle:
  definition result.taxable_base equals $40,400.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00
```

## Cuantías fijas y alternativas personales

```catala
#[test]
declaration scope Test_W8_CA_02_SpouseZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SpouseZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals true
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_SpouseBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SpouseBelow_Oracle:
  definition result.taxable_base equals $40,399.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals true
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_SpouseExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SpouseExact_Oracle:
  definition result.taxable_base equals $40,400.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals true
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_SpouseAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SpouseAbove_Oracle:
  definition result.taxable_base equals $40,400.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals true
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_ChildZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ChildZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_ChildBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ChildBelow_Oracle:
  definition result.taxable_base equals $23,124.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_ChildExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ChildExact_Oracle:
  definition result.taxable_base equals $23,125.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_ChildAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ChildAbove_Oracle:
  definition result.taxable_base equals $23,125.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_OtherZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_OtherZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_OtherBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_OtherBelow_Oracle:
  definition result.taxable_base equals $18,499.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_OtherExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_OtherExact_Oracle:
  definition result.taxable_base equals $18,500.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_OtherAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_OtherAbove_Oracle:
  definition result.taxable_base equals $18,500.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_CollateralZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_CollateralZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_CollateralBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_CollateralBelow_Oracle:
  definition result.taxable_base equals $9,299.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_CollateralExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_CollateralExact_Oracle:
  definition result.taxable_base equals $9,300.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_CollateralAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_CollateralAbove_Oracle:
  definition result.taxable_base equals $9,300.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_ModerateZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ModerateZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_W8_CA_02_ModerateBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ModerateBelow_Oracle:
  definition result.taxable_base equals $71,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_W8_CA_02_ModerateExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ModerateExact_Oracle:
  definition result.taxable_base equals $72,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_W8_CA_02_ModerateAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ModerateAbove_Oracle:
  definition result.taxable_base equals $72,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_W8_CA_02_SevereZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SevereZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_W8_CA_02_SevereBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SevereBelow_Oracle:
  definition result.taxable_base equals $399,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_W8_CA_02_SevereExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SevereExact_Oracle:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_W8_CA_02_SevereAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SevereAbove_Oracle:
  definition result.taxable_base equals $400,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_W8_CA_02_SeniorZero_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SeniorZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_W8_CA_02_SeniorBelow_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SeniorBelow_Oracle:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_W8_CA_02_SeniorExact_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SeniorExact_Oracle:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_W8_CA_02_SeniorAbove_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SeniorAbove_Oracle:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

# Grado reconocido del 33 % y parentesco de hijo.
#[test]
declaration scope Test_W8_CA_02_ModerateWithKinship_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_ModerateWithKinship_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

# El 32,99 % se acredita como None.
#[test]
declaration scope Test_W8_CA_02_BelowModerate_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_BelowModerate_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 74
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

# El 64,99 % sigue en la banda intermedia.
#[test]
declaration scope Test_W8_CA_02_BelowSevere_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_BelowSevere_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

# El 65 % ya está en la banda superior.
#[test]
declaration scope Test_W8_CA_02_SevereWithKinship_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_SevereWithKinship_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_W8_CA_02_GroupIV_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_GroupIV_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.completed_age equals 50
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_W8_CA_02_BelowAge_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_BelowAge_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 74
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_W8_CA_02_AgeWins_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_AgeWins_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_W8_CA_02_DisabilityWins_Oracle:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal
scope Test_W8_CA_02_DisabilityWins_Oracle:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.completed_age equals 76
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.spouse equals true
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $15,956.87
  definition result.state_disability_reduction equals $150,253.03
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $400,000.00
```
