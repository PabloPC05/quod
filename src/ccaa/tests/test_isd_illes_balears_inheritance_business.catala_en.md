> Using Isd_illes_balears_inheritance_business

# W8-IB-06 · Pruebas del Coder · activos y participaciones

```catala
#[test]
declaration scope Test_W8IB06_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_ZeroBelow:
  definition result.exempt_business_value equals -$0.01
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_ZeroAt:
  definition result.exempt_business_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_ZeroAbove:
  definition result.exempt_business_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0095
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_Ordinary:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_Ordinary:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $95.10
  assertion result.family_business_reduction_exact = 95.095
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_Sector:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_Sector:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $99.10
  assertion result.family_business_reduction_exact = 99.099
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_Alternative:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_Alternative:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $95.10
  assertion result.family_business_reduction_exact = 95.095
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_DescendantsPresent:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_DescendantsPresent:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals true
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_OutsideThirdDegree:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_OutsideThirdDegree:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_EarlySale:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_EarlySale:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals true
  definition result.retained_or_death equals false
  definition result.value_preserved equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB06_Coder_ValueLost:
  output result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Coder_ValueLost:
  definition result.exempt_business_value equals $100.10
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```
