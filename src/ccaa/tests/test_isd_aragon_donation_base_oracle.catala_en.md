> Using Isd_aragon_donation_base

# W8-AR-17 · ISD 2026 · Aragón · Donaciones · base liquidable y acumulación · Oracle

El cierre resta importes exactos, limita la liquidable a cero y conserva el signo de la diferencia autonómica. La lista ya contiene las bases acumulables en tres años. El pacto de presente conserva base y comparador de sucesiones.

## Signo de la base y del contraste estatal

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseNegative_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseNegative_Oracle:
  definition result.taxable_base equals -$0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseZero_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseZero_Oracle:
  definition result.taxable_base equals $0.00
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseCent_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseCent_Oracle:
  definition result.taxable_base equals $0.01
  definition result.state_comparator equals $0.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.01
  assertion result.theoretical_taxable_base = $0.01
  assertion result.state_difference = $0.01
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseNoReduction_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseNoReduction_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,000.00
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseSameAsState_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseSameAsState_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 200.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $800.00
  assertion result.theoretical_taxable_base = $800.00
  assertion result.state_difference = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseBelowState_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseBelowState_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 400.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $600.00
  assertion result.theoretical_taxable_base = $600.00
  assertion result.state_difference = -$200.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseFloor_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseFloor_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 1100.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $0.00
  assertion result.theoretical_taxable_base = $0.00
  assertion result.state_difference = -$800.00
```

## Acumulación, pleno dominio y redondeo final

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseOnePrior_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseOnePrior_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$50.00]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,050.00
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseSeveralPrior_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseSeveralPrior_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$50.00; $100.01]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,150.01
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseFullOwnership_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseFullOwnership_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $200.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,200.00
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseCombined_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseCombined_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$50.00; $100.01]
  definition result.split_ownership_increment equals $200.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $1,000.00
  assertion result.theoretical_taxable_base = $1,350.01
  assertion result.state_difference = $200.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseSingleRounding_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseSingleRounding_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.004
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.004
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $999.99
  assertion result.theoretical_taxable_base = $999.99
  assertion result.state_difference = $199.99
```

## Aislamiento de cada concepto

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseBusiness_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseBusiness_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 99.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $901.00
  assertion result.theoretical_taxable_base = $901.00
  assertion result.state_difference = $101.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseStartup_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseStartup_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 198.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $802.00
  assertion result.theoretical_taxable_base = $802.00
  assertion result.state_difference = $2.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseFamily_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseFamily_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 300.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $700.00
  assertion result.theoretical_taxable_base = $700.00
  assertion result.state_difference = -$100.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseFirstHome_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseFirstHome_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 0.0
  definition result.first_home_reduction_exact equals 250.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $750.00
  assertion result.theoretical_taxable_base = $750.00
  assertion result.state_difference = -$50.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseCompatible_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseCompatible_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 20.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 100.0
  definition result.first_home_reduction_exact equals 300.0
  definition result.succession_state_comparator equals $0.00
  assertion result.reduced_taxable_base = $580.00
  assertion result.theoretical_taxable_base = $580.00
  assertion result.state_difference = -$220.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBasePresentAgreement_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBasePresentAgreement_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals [$250.00]
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals true
  definition result.succession_agreement_base equals $2,000.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 300.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $1,850.00
  assertion result.reduced_taxable_base = $1,700.00
  assertion result.theoretical_taxable_base = $1,950.00
  assertion result.state_difference = -$150.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBaseOrdinaryGift_Oracle:
  result scope Isd_aragon_donation_base.AragonIsdDonationBase

scope Test_AragonIsdDonationBaseOrdinaryGift_Oracle:
  definition result.taxable_base equals $1,000.00
  definition result.state_comparator equals $800.00
  definition result.retained_state_reductions equals 0.0
  definition result.prior_reduced_bases equals []
  definition result.split_ownership_increment equals $0.00
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $2,000.00
  definition result.family_business_reduction_exact equals 0.0
  definition result.startup_reduction_exact equals 0.0
  definition result.family_reduction_exact equals 300.0
  definition result.first_home_reduction_exact equals 0.0
  definition result.succession_state_comparator equals $1,850.00
  assertion result.reduced_taxable_base = $700.00
  assertion result.theoretical_taxable_base = $700.00
  assertion result.state_difference = -$100.00
```
