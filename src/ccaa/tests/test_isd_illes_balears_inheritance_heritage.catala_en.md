> Using Isd_illes_balears_inheritance_heritage

# W8-IB-08 · Pruebas del Coder · patrimonio histórico

```catala
#[test]
declaration scope Test_W8IB08_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_ZeroBelow:
  definition result.heritage_value equals -$0.01
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.00
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_ZeroAt:
  definition result.heritage_value equals $0.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.00
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_ZeroAbove:
  definition result.heritage_value equals $0.01
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $0.01
  assertion result.historical_heritage_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_Local:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_Local:
  definition result.heritage_value equals $100.50
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $99.50
  assertion result.historical_heritage_reduction_exact = 99.495
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_Other:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_Other:
  definition result.heritage_value equals $100.50
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $95.48
  assertion result.historical_heritage_reduction_exact = 95.475
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_Unprotected:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_Unprotected:
  definition result.heritage_value equals $100.50
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_OtherRelative:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_OtherRelative:
  definition result.heritage_value equals $100.50
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_EarlySale:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_EarlySale:
  definition result.heritage_value equals $100.50
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals false
  definition result.value_preserved equals true
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB08_Coder_ValueLost:
  output result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Coder_ValueLost:
  definition result.heritage_value equals $100.50
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals false
  assertion result.historical_heritage_reduction = $0.00
  assertion result.historical_heritage_reduction_exact = 0.0
```
