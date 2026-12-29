> Using Isd_illes_balears_inheritance_base

# W8-IB-12 · ISD 2026 · Illes Balears · Sucesiones · base liquidable y acumulación

ADR 084 · CCAA_ILLES_BALEARS 20

Las reducciones exactas se agregan antes del redondeo. La liquidable tiene suelo cero y su
diferencia con la estatal conserva el signo. Solo la teórica suma antecedentes y pleno
dominio.

La lista se recibe filtrada por el plazo de cuatro años. Se prueba vacía por ausencia de actos
admisibles, con una adquisición en el límite y con varias anteriores.

```catala
#[test]
declaration scope Test_W8IB12_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Negative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $0.00)
  assertion (result.state_difference = $0.00)

#[test]
declaration scope Test_W8IB12_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Zero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $0.00)
  assertion (result.state_difference = $0.00)

#[test]
declaration scope Test_W8IB12_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Cent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.01)
  assertion (result.theoretical_taxable_base = $0.01)
  assertion (result.state_difference = $0.01)

# El acto de hace cuatro años y un día queda fuera de la lista.
#[test]
declaration scope Test_W8IB12_BeyondFourYears_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_BeyondFourYears_Oracle:
  definition result.taxable_base equals $5,000.00
  definition result.state_comparator equals $5,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $5,000.00)
  assertion (result.theoretical_taxable_base = $5,000.00)
  assertion (result.state_difference = $0.00)

#[test]
declaration scope Test_W8IB12_FourYears_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_FourYears_Oracle:
  definition result.taxable_base equals $5,000.00
  definition result.state_comparator equals $5,000.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$2,000.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $5,000.00)
  assertion (result.theoretical_taxable_base = $7,000.00)
  assertion (result.state_difference = $0.00)

#[test]
declaration scope Test_W8IB12_SeveralWithinFourYears_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_SeveralWithinFourYears_Oracle:
  definition result.taxable_base equals $5,000.00
  definition result.state_comparator equals $4,500.00
  definition result.retained_state_reductions equals 100.0
  definition result.prior_reduced_bases equals [$2,000.00; $1,000.00]
  definition result.split_ownership_increment equals $500.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $4,900.00)
  assertion (result.theoretical_taxable_base = $8,400.00)
  assertion (result.state_difference = $400.00)

#[test]
declaration scope Test_W8IB12_SplitOwnershipOnly_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_SplitOwnershipOnly_Oracle:
  definition result.taxable_base equals $5,000.00
  definition result.state_comparator equals $4,900.00
  definition result.retained_state_reductions equals 100.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $500.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $4,900.00)
  assertion (result.theoretical_taxable_base = $5,400.00)
  assertion (result.state_difference = $0.00)

#[test]
declaration scope Test_W8IB12_Exhausted_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_Exhausted_Oracle:
  definition result.taxable_base equals $10.00
  definition result.state_comparator equals $8.00
  definition result.retained_state_reductions equals 11.0
  definition result.prior_reduced_bases equals [$300.00]
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.0
  assertion (result.reduced_taxable_base = $0.00)
  assertion (result.theoretical_taxable_base = $300.00)
  assertion (result.state_difference = -$8.00)

# 1 − 0,0095 − 0,005 = 0,9855.
#[test]
declaration scope Test_W8IB12_ExactBeforeRounding_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_ExactBeforeRounding_Oracle:
  definition result.taxable_base equals $1.00
  definition result.state_comparator equals $1.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.relationship_reduction_exact equals 0.0
  definition result.disability_reduction_exact equals 0.0
  definition result.habitual_home_reduction_exact equals 0.0
  definition result.life_insurance_reduction_exact equals 0.0
  definition result.family_business_reduction_exact equals 0.0095
  definition result.startup_reduction_exact equals 0.0
  definition result.historical_heritage_reduction_exact equals 0.0
  definition result.repeat_reduction_exact equals 0.0
  definition result.farm_reduction_exact equals 0.0
  definition result.vehicle_reduction_exact equals 0.005
  assertion (result.reduced_taxable_base = $0.99)
  assertion (result.theoretical_taxable_base = $0.99)
  assertion (result.state_difference = -$0.01)

# Reducciones autonómicas por 111.000 € más un remanente estatal de 500 €.
#[test]
declaration scope Test_W8IB12_AllConcepts_Oracle:
  result scope Isd_illes_balears_inheritance_base.BalearicIslandsIsdInheritanceBase

scope Test_W8IB12_AllConcepts_Oracle:
  definition result.taxable_base equals $200,000.00
  definition result.state_comparator equals $120,000.00
  definition result.retained_state_reductions equals 500.0
  definition result.prior_reduced_bases equals [$10,000.00]
  definition result.split_ownership_increment equals $500.00
  definition result.relationship_reduction_exact equals 25000.0
  definition result.disability_reduction_exact equals 48000.0
  definition result.habitual_home_reduction_exact equals 10000.0
  definition result.life_insurance_reduction_exact equals 12000.0
  definition result.family_business_reduction_exact equals 9500.0
  definition result.startup_reduction_exact equals 500.0
  definition result.historical_heritage_reduction_exact equals 950.0
  definition result.repeat_reduction_exact equals 50.0
  definition result.farm_reduction_exact equals 4000.0
  definition result.vehicle_reduction_exact equals 1000.0
  assertion (result.reduced_taxable_base = $88,500.00)
  assertion (result.theoretical_taxable_base = $99,000.00)
  assertion (result.state_difference = -$31,500.00)
```
