> Using Isd_illes_balears_inheritance_heritage

# W8-IB-08 · ISD 2026 · Illes Balears · Sucesiones · patrimonio histórico

ADR 084 · CCAA_ILLES_BALEARS 29 · CCAA_ILLES_BALEARS 30

El patrimonio balear da el 99 % y el resto de patrimonio exento el 95 %. En ambas vías se
exige parentesco, permanencia de cinco años o fallecimiento y conservación del valor.

```catala
#[test]
declaration scope Test_W8IB08_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Negative_Oracle:
  definition result.heritage_value equals -$0.01
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB08_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Zero_Oracle:
  definition result.heritage_value equals $0.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB08_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Cent_Oracle:
  definition result.heritage_value equals $0.01
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $0.01)
  assertion (result.historical_heritage_reduction_exact = 0.0099)

#[test]
declaration scope Test_W8IB08_Balearic_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Balearic_Oracle:
  definition result.heritage_value equals $5,000.49
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $4,950.49)
  assertion (result.historical_heritage_reduction_exact = 4950.4851)

#[test]
declaration scope Test_W8IB08_OtherExempt_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_OtherExempt_Oracle:
  definition result.heritage_value equals $5,000.49
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $4,750.47)
  assertion (result.historical_heritage_reduction_exact = 4750.4655)

#[test]
declaration scope Test_W8IB08_Unprotected_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_Unprotected_Oracle:
  definition result.heritage_value equals $5,000.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB08_OtherRelative_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_OtherRelative_Oracle:
  definition result.heritage_value equals $5,000.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB08_RetentionBreach_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_RetentionBreach_Oracle:
  definition result.heritage_value equals $5,000.00
  definition result.balearic_heritage equals false
  definition result.other_exempt_heritage equals true
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals false
  definition result.value_preserved equals true
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB08_ValueLoss_Oracle:
  result scope Isd_illes_balears_inheritance_heritage.BalearicIslandsIsdInheritanceHeritage

scope Test_W8IB08_ValueLoss_Oracle:
  definition result.heritage_value equals $5,000.00
  definition result.balearic_heritage equals true
  definition result.other_exempt_heritage equals false
  definition result.spouse_or_descendant equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals false
  assertion (result.historical_heritage_reduction = $0.00)
  assertion (result.historical_heritage_reduction_exact = 0.0)
```
