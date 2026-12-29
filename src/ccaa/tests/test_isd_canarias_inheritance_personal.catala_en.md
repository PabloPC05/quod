> Using Isd_canarias_inheritance_personal
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-CA-02 · Coder · ADR 083 · ISD 2026 · Canarias · Sucesiones · parentesco, discapacidad o edad

```catala
#[test]
declaration scope Test_CA02_Negative:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Negative:
  definition result.taxable_base equals -$0.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cent:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cent:
  definition result.taxable_base equals $0.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.01
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age0:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age0:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age9:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age9:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age10:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age10:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age11:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age11:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 11
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age14:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age14:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 14
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age15:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age15:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age16:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age16:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 16
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age17:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age17:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 17
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age18:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age18:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age19:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age19:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 19
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age20:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age20:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 20
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age21:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age21:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Age22:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Age22:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 22
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap138650Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap138650Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap138650Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap138650Below:
  definition result.taxable_base equals $138,649.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,649.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap138650At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap138650At:
  definition result.taxable_base equals $138,650.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap138650Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap138650Above:
  definition result.taxable_base equals $138,650.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $138,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap92150Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap92150Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap92150Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap92150Below:
  definition result.taxable_base equals $92,149.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,149.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap92150At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap92150At:
  definition result.taxable_base equals $92,150.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap92150Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap92150Above:
  definition result.taxable_base equals $92,150.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 10
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $92,150.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap57650Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap57650Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap57650Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap57650Below:
  definition result.taxable_base equals $57,649.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,649.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap57650At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap57650At:
  definition result.taxable_base equals $57,650.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap57650Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap57650Above:
  definition result.taxable_base equals $57,650.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 15
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $57,650.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap40400Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap40400Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap40400Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap40400Below:
  definition result.taxable_base equals $40,399.99
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,399.99
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap40400At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap40400At:
  definition result.taxable_base equals $40,400.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Cap40400Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Cap40400Above:
  definition result.taxable_base equals $40,400.01
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 18
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Spouse:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Spouse:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 66
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals true
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $40,400.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed23125Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed23125Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed23125Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed23125Below:
  definition result.taxable_base equals $23,124.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed23125At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed23125At:
  definition result.taxable_base equals $23,125.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed23125Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed23125Above:
  definition result.taxable_base equals $23,125.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed18500Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed18500Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed18500Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed18500Below:
  definition result.taxable_base equals $18,499.99
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed18500At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed18500At:
  definition result.taxable_base equals $18,500.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIFixed18500Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIFixed18500Above:
  definition result.taxable_base equals $18,500.01
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $18,500.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIIFixed9300Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIIFixed9300Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIIFixed9300Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIIFixed9300Below:
  definition result.taxable_base equals $9,299.99
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIIFixed9300At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIIFixed9300At:
  definition result.taxable_base equals $9,300.00
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIIIFixed9300Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIIIFixed9300Above:
  definition result.taxable_base equals $9,300.01
  definition result.relationship_group equals GroupIII
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $9,300.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_GroupIVFixed0At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_GroupIVFixed0At:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 40
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Personal72000Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal72000Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 74
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Personal72000Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal72000Below:
  definition result.taxable_base equals $71,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 74
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Personal72000At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal72000At:
  definition result.taxable_base equals $72,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 74
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Personal72000Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal72000Above:
  definition result.taxable_base equals $72,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 74
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Personal125000Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal125000Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_CA02_Personal125000Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal125000Below:
  definition result.taxable_base equals $124,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_CA02_Personal125000At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal125000At:
  definition result.taxable_base equals $125,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_CA02_Personal125000Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal125000Above:
  definition result.taxable_base equals $125,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_CA02_Personal400000Zero:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal400000Zero:
  definition result.taxable_base equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 76
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_CA02_Personal400000Below:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal400000Below:
  definition result.taxable_base equals $399,999.99
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 76
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_CA02_Personal400000At:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal400000At:
  definition result.taxable_base equals $400,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 76
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_CA02_Personal400000Above:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Personal400000Above:
  definition result.taxable_base equals $400,000.01
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 76
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_CA02_AgeBeatsDisability:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_AgeBeatsDisability:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupII
  definition result.completed_age equals 75
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $23,125.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $125,000.00
  assertion result.selected_personal_reduction = $125,000.00

#[test]
declaration scope Test_CA02_StateAlternative:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_StateAlternative:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $47,858.59
  definition result.state_disability_reduction equals $85,000.00
  assertion result.relationship_reduction = $47,858.59
  assertion result.disability_reduction = $85,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $85,000.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA02_ConflictingKinship.
declaration scope Reject_CA02_ConflictingKinship:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Reject_CA02_ConflictingKinship:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 9
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals true
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00

# Debe fallar una aserción del contrato al ejecutar con -s Reject_CA02_GroupIAge.
declaration scope Reject_CA02_GroupIAge:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Reject_CA02_GroupIAge:
  definition result.taxable_base equals $500,000.00
  definition result.relationship_group equals GroupI
  definition result.completed_age equals 21
  definition result.taxpayer_disability_level equals None
  definition result.spouse equals false
  definition result.child_or_adopted equals true
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00

# Fronteras de los hechos que el expediente entrega ya calificados (ADR 083 §§1–2).

#[test]
declaration scope Test_CA02_Degree0:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree0:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 0% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Degree32_99:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree32_99:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 32.99% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $0.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $0.00

#[test]
declaration scope Test_CA02_Degree33:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree33:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 33% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Degree33_01:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree33_01:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 33.01% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Degree64_99:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree64_99:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 64.99% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $72,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $72,000.00

#[test]
declaration scope Test_CA02_Degree65:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree65:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 65% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00

#[test]
declaration scope Test_CA02_Degree65_01:
  output result scope Isd_canarias_inheritance_personal.IsdCanariasPersonal

scope Test_CA02_Degree65_01:
  definition result.taxable_base equals $10,000.00
  definition result.relationship_group equals GroupIV
  definition result.completed_age equals 41
  definition result.taxpayer_disability_level equals
    let degree equals 65.01% in
    if degree >= 65% then AtLeast65 else if degree >= 33% then Between33And65 else None
  definition result.spouse equals false
  definition result.child_or_adopted equals false
  definition result.state_relationship_reduction equals $0.00
  definition result.state_disability_reduction equals $0.00
  assertion result.relationship_reduction = $0.00
  assertion result.disability_reduction = $400,000.00
  assertion result.age_reduction = $0.00
  assertion result.selected_personal_reduction = $400,000.00
```
