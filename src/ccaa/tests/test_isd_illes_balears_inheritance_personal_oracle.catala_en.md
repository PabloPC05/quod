> Using Isd_illes_balears_inheritance_personal
> Using Isd_state_tariff_and_tax
> Using Fiscal_types

# W8-IB-04 · ISD 2026 · Illes Balears · Sucesiones · parentesco y discapacidad

ADR 084 · CCAA_ILLES_BALEARS 21 · CCAA_ILLES_BALEARS 22

Se contrasta el suplemento por cada año que falta para los 21 y el máximo alcanzado a los 17.
La discapacidad se añade solo por obligación personal y la psíquica alcanza el importe
superior desde el 33 %.

Los importes son salidas fijas. Se acotan entre sus céntimos vecinos y se aísla el suplemento
de un año sobre 25.000 €. Los grados de entrada se expresan mediante las tres categorías de
Fiscal_types.

```catala
#[test]
declaration scope Test_W8IB04_Newborn_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Newborn_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 0
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $0.00)
  assertion (result.relationship_reduction > $49,999.99)
  assertion (result.relationship_reduction < $50,000.01)

#[test]
declaration scope Test_W8IB04_Age16_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Age16_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 16
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB04_Age17_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Age17_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 17
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $50,000.00)
  assertion (result.relationship_reduction_exact = 50000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB04_Age18_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Age18_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 18
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $43,750.00)
  assertion (result.relationship_reduction_exact = 43750.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB04_Age20_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Age20_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 20
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $31,250.00)
  assertion (result.relationship_reduction_exact = 31250.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion ((result.relationship_reduction - $25,000.00) > $0.00)
  assertion ((result.relationship_reduction - $25,000.00) > $6,249.99)
  assertion ((result.relationship_reduction - $25,000.00) = $6,250.00)
  assertion ((result.relationship_reduction - $25,000.00) < $6,250.01)

#[test]
declaration scope Test_W8IB04_Age21_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Age21_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 21
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $25,000.00)
  assertion (result.relationship_reduction_exact = 25000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $0.00)
  assertion (result.relationship_reduction > $24,999.99)
  assertion (result.relationship_reduction < $25,000.01)

#[test]
declaration scope Test_W8IB04_Age22_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Age22_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 22
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $25,000.00)
  assertion (result.relationship_reduction_exact = 25000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB04_EquivalentSpouse_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_EquivalentSpouse_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.equivalent_spouse equals true
  definition result.completed_age equals 42
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $25,000.00)
  assertion (result.relationship_reduction_exact = 25000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB04_ThirdGroup_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_ThirdGroup_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 42
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $8,000.00)
  assertion (result.relationship_reduction_exact = 8000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $0.00)
  assertion (result.relationship_reduction > $7,999.99)
  assertion (result.relationship_reduction < $8,000.01)

#[test]
declaration scope Test_W8IB04_FourthGroup_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_FourthGroup_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 42
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $1,000.00)
  assertion (result.relationship_reduction_exact = 1000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
  assertion (result.relationship_reduction > $0.00)
  assertion (result.relationship_reduction > $999.99)
  assertion (result.relationship_reduction < $1,000.01)

#[test]
declaration scope Test_W8IB04_MentalBelow33_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_MentalBelow33_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 40
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals true
  assertion (result.relationship_reduction = $8,000.00)
  assertion (result.relationship_reduction_exact = 8000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB04_Physical33ToBelow65_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_Physical33ToBelow65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 55
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $25,000.00)
  assertion (result.relationship_reduction_exact = 25000.0)
  assertion (result.disability_reduction = $48,000.00)
  assertion (result.disability_reduction_exact = 48000.0)
  assertion (result.disability_reduction > $0.00)
  assertion (result.disability_reduction > $47,999.99)
  assertion (result.disability_reduction < $48,000.01)

#[test]
declaration scope Test_W8IB04_PhysicalAtLeast65_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_PhysicalAtLeast65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 60
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.mental_disability equals false
  assertion (result.relationship_reduction = $8,000.00)
  assertion (result.relationship_reduction_exact = 8000.0)
  assertion (result.disability_reduction = $300,000.00)
  assertion (result.disability_reduction_exact = 300000.0)
  assertion (result.disability_reduction > $0.00)
  assertion (result.disability_reduction > $299,999.99)
  assertion (result.disability_reduction < $300,000.01)

#[test]
declaration scope Test_W8IB04_MentalFrom33_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_MentalFrom33_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 19
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.mental_disability equals true
  assertion (result.relationship_reduction = $37,500.00)
  assertion (result.relationship_reduction_exact = 37500.0)
  assertion (result.disability_reduction = $300,000.00)
  assertion (result.disability_reduction_exact = 300000.0)

#[test]
declaration scope Test_W8IB04_MentalAtLeast65_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_MentalAtLeast65_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 40
  definition result.personal_obligation equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.mental_disability equals true
  assertion (result.relationship_reduction = $1,000.00)
  assertion (result.relationship_reduction_exact = 1000.0)
  assertion (result.disability_reduction = $300,000.00)
  assertion (result.disability_reduction_exact = 300000.0)

#[test]
declaration scope Test_W8IB04_RealObligation_Oracle:
  result scope Isd_illes_balears_inheritance_personal.BalearicIslandsIsdInheritancePersonal

scope Test_W8IB04_RealObligation_Oracle:
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.equivalent_spouse equals false
  definition result.completed_age equals 45
  definition result.personal_obligation equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.mental_disability equals true
  assertion (result.relationship_reduction = $25,000.00)
  assertion (result.relationship_reduction_exact = 25000.0)
  assertion (result.disability_reduction = $0.00)
  assertion (result.disability_reduction_exact = 0.0)
```
