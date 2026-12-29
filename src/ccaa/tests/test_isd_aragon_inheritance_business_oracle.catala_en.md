> Using Isd_aragon_inheritance_business

# W8-AR-08 · ISD 2026 · Aragón · Sucesiones · negocio y participaciones · Oracle

Se verifica el 99 % del valor neto y la opción en plazo. La exención de los dos ejercicios previos, el parentesco hasta tercer grado, la actividad de tres años y la permanencia de cinco llegan como indicadores. En terceros se compara la plantilla equivalente con la del año anterior.

## Empresa individual y conservación de la actividad

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessNegative_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessNegative_Oracle:
  definition result.business_value equals -$0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessZero_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessZero_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessCent_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessCent_Oracle:
  definition result.business_value equals $0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessRoundUp_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessRoundUp_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessRoundDown_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessRoundDown_Oracle:
  definition result.business_value equals $100.51
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $99.50
  assertion result.family_business_reduction_exact = 99.5049
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessNoExemption_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessNoExemption_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessLate_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessLate_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals false
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessEarlyDisposal_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessEarlyDisposal_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessDeath_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessDeath_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals true
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessContribution_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessContribution_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals true
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessThirdDegree_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessThirdDegree_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals true
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessExistingDescendants_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessExistingDescendants_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals true
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessFourthDegree_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessFourthDegree_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals true
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

## Participaciones exentas en el devengo

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessShareValue_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessShareValue_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessIneligibleRight_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessIneligibleRight_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessValueLoss_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessValueLoss_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessNoCurrentExemption_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessNoCurrentExemption_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals false
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessSharesSold_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessSharesSold_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessSharesTransferred_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessSharesTransferred_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals true
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessLateShareElection_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessLateShareElection_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals false
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessDeathBeforeFiveYears_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessDeathBeforeFiveYears_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals true
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals true
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

## Terceros con actividad en los tres períodos y plantilla previa de 1,5

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessNoWorker_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessNoWorker_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessOneWorker_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessOneWorker_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessTwoWorkers_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessTwoWorkers_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 2
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessInactivePeriod_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessInactivePeriod_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessWorkforceBelow_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessWorkforceBelow_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceBusinessWorkforceAbove_Oracle:
  result scope Isd_aragon_inheritance_business.AragonIsdInheritanceBusiness

scope Test_AragonIsdInheritanceBusinessWorkforceAbove_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.spouse_or_descendant equals false
  definition result.no_descendants equals false
  definition result.alternative_relative equals false
  definition result.shares_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.51
  definition result.asset_is_shares equals true
  definition result.eligible_share_right equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```
