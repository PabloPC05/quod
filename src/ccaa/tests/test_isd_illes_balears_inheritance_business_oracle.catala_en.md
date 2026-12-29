> Using Isd_illes_balears_inheritance_business

# W8-IB-06 · ISD 2026 · Illes Balears · Sucesiones · activos y participaciones

ADR 084 · CCAA_ILLES_BALEARS 25 · CCAA_ILLES_BALEARS 26 · CCAA_ILLES_BALEARS 27

El 95 % general y el 99 % sectorial se aplican al valor exento. Los ascendientes y colaterales
hasta tercer grado requieren ausencia de descendientes.

El parentesco alternativo y el mantenimiento a cinco años llegan acreditados. Se prueba la
pérdida del beneficio por separado de la minoración sustancial. El mes de regularización
carece de entrada temporal.

```catala
#[test]
declaration scope Test_W8IB06_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Negative_Oracle:
  definition result.exempt_business_value equals -$0.01
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB06_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Zero_Oracle:
  definition result.exempt_business_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB06_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Cent_Oracle:
  definition result.exempt_business_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $0.01)
  assertion (result.family_business_reduction_exact = 0.0095)

#[test]
declaration scope Test_W8IB06_General_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_General_Oracle:
  definition result.exempt_business_value equals $10,000.11
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $9,500.10)
  assertion (result.family_business_reduction_exact = 9500.1045)

#[test]
declaration scope Test_W8IB06_Sector_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_Sector_Oracle:
  definition result.exempt_business_value equals $10,000.51
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $9,900.50)
  assertion (result.family_business_reduction_exact = 9900.5049)

#[test]
declaration scope Test_W8IB06_ThirdDegree_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_ThirdDegree_Oracle:
  definition result.exempt_business_value equals $10,000.00
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $9,500.00)
  assertion (result.family_business_reduction_exact = 9500.0)

#[test]
declaration scope Test_W8IB06_AlternativeSector_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_AlternativeSector_Oracle:
  definition result.exempt_business_value equals $10,000.00
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.cultural_scientific_or_sports equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $9,900.00)
  assertion (result.family_business_reduction_exact = 9900.0)

#[test]
declaration scope Test_W8IB06_DescendantsPresent_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_DescendantsPresent_Oracle:
  definition result.exempt_business_value equals $10,000.00
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals true
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB06_FourthDegree_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_FourthDegree_Oracle:
  definition result.exempt_business_value equals $10,000.00
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals true
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB06_RetentionBreach_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_RetentionBreach_Oracle:
  definition result.exempt_business_value equals $10,000.00
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals false
  definition result.retained_or_death equals false
  definition result.value_preserved equals true
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB06_ValueLoss_Oracle:
  result scope Isd_illes_balears_inheritance_business.BalearicIslandsIsdInheritanceBusiness

scope Test_W8IB06_ValueLoss_Oracle:
  definition result.exempt_business_value equals $10,000.00
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.cultural_scientific_or_sports equals true
  definition result.retained_or_death equals true
  definition result.value_preserved equals false
  assertion (result.family_business_reduction = $0.00)
  assertion (result.family_business_reduction_exact = 0.0)
```
