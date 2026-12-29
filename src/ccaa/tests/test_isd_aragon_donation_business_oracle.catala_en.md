> Using Isd_aragon_donation_business

# W8-AR-14 · ISD 2026 · Aragón · Donaciones · empresa y participaciones · Oracle

El art. 132-1 permite la empresa sin edad mínima. En participaciones se prueba la edad de 60 años o incapacidad y la dirección remunerada por encima del 50 %. El parentesco, los períodos y el mantenimiento llegan clasificados. El mes de regularización del 132-4 queda fuera de las salidas.

## Empresa individual y conservación de la actividad

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessNegative_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessNegative_Oracle:
  definition result.business_value equals -$0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessZero_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessZero_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessCent_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessCent_Oracle:
  definition result.business_value equals $0.01
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessRoundUp_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessRoundUp_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessRoundDown_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessRoundDown_Oracle:
  definition result.business_value equals $100.51
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.50
  assertion result.family_business_reduction_exact = 99.5049
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessNoExemption_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessNoExemption_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessLate_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessLate_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals false
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessEarlyDisposal_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessEarlyDisposal_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessDeath_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessDeath_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals true
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessContribution_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessContribution_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals true
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessStateOption_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessStateOption_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 50
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessYoungDonor_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessYoungDonor_Oracle:
  definition result.business_value equals $100.49
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 0.0
  definition result.exemption_met equals false
  definition result.donor_age equals 40
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals false
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.49
  assertion result.family_business_reduction_exact = 99.4851
```

## Participaciones exentas en el devengo

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessAge0_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessAge0_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessAge59_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessAge59_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessAge60_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessAge60_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessAge61_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessAge61_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 61
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessIncapacity_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessIncapacity_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals true
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessIncomeZero_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessIncomeZero_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.0
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessIncomeBelow_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessIncomeBelow_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.4999
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessIncomeHalf_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessIncomeHalf_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessIncomeAbove_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessIncomeAbove_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessBoardOnly_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessBoardOnly_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals false
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessIneligibleRight_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessIneligibleRight_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals false
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessValueLoss_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessValueLoss_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals false
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessNoCurrentExemption_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessNoCurrentExemption_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals true
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals false
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessSharesSold_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessSharesSold_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessSharesTransferred_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessSharesTransferred_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals true
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessLateShareElection_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessLateShareElection_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals false
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessDeathBeforeFiveYears_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessDeathBeforeFiveYears_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals true
  definition result.other_recipient equals false
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals false
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals true
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 0.0
  definition result.minimum_workforce equals 0.0
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

## Terceros con actividad en los tres períodos y plantilla previa de 1,5

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessNoWorker_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessNoWorker_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 0
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessOneWorker_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessOneWorker_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessTwoWorkers_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessTwoWorkers_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 2
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessInactivePeriod_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessInactivePeriod_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals false
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.5
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessWorkforceBelow_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessWorkforceBelow_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.49
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_AragonIsdDonationBusinessWorkforceAbove_Oracle:
  result scope Isd_aragon_donation_business.AragonIsdDonationBusiness

scope Test_AragonIsdDonationBusinessWorkforceAbove_Oracle:
  definition result.business_value equals $0.00
  definition result.exempt_in_prior_two_years equals false
  definition result.qualifying_share_value equals 75.125
  definition result.exemption_met equals true
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.recipient_directs equals true
  definition result.direction_income_share equals 0.5001
  definition result.relative_eligible equals false
  definition result.other_recipient equals true
  definition result.share_right_eligible equals true
  definition result.value_preserved equals true
  definition result.elected_in_time equals true
  definition result.retained_five_years equals true
  definition result.permitted_transfer equals false
  definition result.acquirer_died equals false
  definition result.active_three_periods equals true
  definition result.full_time_employees equals 1
  definition result.prior_workforce equals 1.5
  definition result.minimum_workforce equals 1.51
  definition result.asset_is_shares equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $74.37
  assertion result.family_business_reduction_exact = 74.37375
```
