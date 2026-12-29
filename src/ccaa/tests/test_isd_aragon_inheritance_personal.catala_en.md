> Using Isd_aragon_inheritance_personal
> Using Fiscal_types

# W8-AR-05 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap0Zero:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap0Zero:
  definition result.taxable_base equals $0.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap0Below:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap0Below:
  definition result.taxable_base equals -$0.01
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap0At:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap0At:
  definition result.taxable_base equals $0.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap0Above:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap0Above:
  definition result.taxable_base equals $0.01
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.01
  assertion result.minor_reduction_exact = 0.01
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap3000000Zero:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap3000000Zero:
  definition result.taxable_base equals $0.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap3000000Below:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap3000000Below:
  definition result.taxable_base equals $2,999,999.99
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $2,999,999.99
  assertion result.minor_reduction_exact = 2999999.99
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap3000000At:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap3000000At:
  definition result.taxable_base equals $3,000,000.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $3,000,000.00
  assertion result.minor_reduction_exact = 3000000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Cap3000000Above:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Cap3000000Above:
  definition result.taxable_base equals $3,000,000.01
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $3,000,000.00
  assertion result.minor_reduction_exact = 3000000.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Age0:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Age0:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 0
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $100.00
  assertion result.minor_reduction_exact = 100.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Age17:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Age17:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $100.00
  assertion result.minor_reduction_exact = 100.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Age18:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Age18:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 18
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Age19:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Age19:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 19
  definition result.child equals true
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Disability0:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Disability0:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Disability64:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Disability64:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals Between33And65
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Disability65:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Disability65:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $100.00
  assertion result.disability_reduction_exact = 100.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Disability66:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Disability66:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $100.00
  assertion result.disability_reduction_exact = 100.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Disability100:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Disability100:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals false
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $100.00
  assertion result.disability_reduction_exact = 100.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Victim:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Victim:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals true
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $100.00
  assertion result.victim_reduction_exact = 100.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Unrelated:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Unrelated:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals false
  definition result.taxpayer_disability_level equals None
  definition result.spouse_or_direct_relative equals false
  definition result.recognized_fatal_violence_or_terrorism equals true
  assertion result.minor_reduction = $0.00
  assertion result.minor_reduction_exact = 0.0
  assertion result.disability_reduction = $0.00
  assertion result.disability_reduction_exact = 0.0
  assertion result.victim_reduction = $0.00
  assertion result.victim_reduction_exact = 0.0

#[test]
declaration scope Test_AragonIsdInheritancePersonal_Concurrent:
  output result scope Isd_aragon_inheritance_personal.AragonIsdInheritancePersonal

scope Test_AragonIsdInheritancePersonal_Concurrent:
  definition result.taxable_base equals $100.00
  definition result.completed_age equals 17
  definition result.child equals true
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.spouse_or_direct_relative equals true
  definition result.recognized_fatal_violence_or_terrorism equals true
  assertion result.minor_reduction = $100.00
  assertion result.minor_reduction_exact = 100.0
  assertion result.disability_reduction = $100.00
  assertion result.disability_reduction_exact = 100.0
  assertion result.victim_reduction = $100.00
  assertion result.victim_reduction_exact = 100.0
```
