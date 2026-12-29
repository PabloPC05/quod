> Using Isd_extremadura_donation_business
> Using Isd_state_tariff_and_tax

# W8-EX-10 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessBusinessBelow:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessBusinessBelow:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals -$0.01
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.00
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessBusinessAt:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessBusinessAt:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.00
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessBusinessAbove:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessBusinessAbove:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.01
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0099
  assertion result.family_business_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessServiceYears0:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessServiceYears0:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 0
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessServiceYears4:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessServiceYears4:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 4
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessServiceYears5:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessServiceYears5:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessServiceYears6:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessServiceYears6:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 6
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessContinuousManagementYears0:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessContinuousManagementYears0:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessContinuousManagementYears2:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessContinuousManagementYears2:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 2
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessContinuousManagementYears3:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessContinuousManagementYears3:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessContinuousManagementYears4:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessContinuousManagementYears4:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 4
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessNoContract:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessNoContract:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessPartner:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessPartner:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals true
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedAdjudicated:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedAdjudicated:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals false
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedWealthExemption:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedWealthExemption:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals false
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedRetainedOrDeath:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedRetainedOrDeath:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals false
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedFiscalDomicileMaintained:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedFiscalDomicileMaintained:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals false
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedOptionValid:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedOptionValid:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals false
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedPaymentValid:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedPaymentValid:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals false
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedBusinessOrSharesElected:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedBusinessOrSharesElected:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals false
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDonor0:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDonor0:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDonor64:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDonor64:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDonor65:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDonor65:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDonor66:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDonor66:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 66
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessIncapacity:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessIncapacity:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals true
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedIncomeCeased:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedIncomeCeased:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals false
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedValuePreserved:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedValuePreserved:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals false
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessIndividualShareZero:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessIndividualShareZero:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessIndividualShareBelow:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessIndividualShareBelow:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessIndividualShareAt:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessIndividualShareAt:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessIndividualShareAbove:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessIndividualShareAbove:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessFamilyShareZero:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessFamilyShareZero:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessFamilyShareBelow:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessFamilyShareBelow:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1999
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessFamilyShareAt:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessFamilyShareAt:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessFamilyShareAbove:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessFamilyShareAbove:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2001
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareZero:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareZero:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.0
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareBelow:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareBelow:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.4999
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareAt:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareAt:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareAbove:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDirectionIncomeShareAbove:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareZero:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareZero:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareBelow:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareBelow:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.4999
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareAt:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareAt:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareAbove:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessAcquirerFamilyShareAbove:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5001
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessNoEquity:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessNoEquity:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessNegativeEquity:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessNegativeEquity:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals -$0.01
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessExcessDebt:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessExcessDebt:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $81.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessCapped:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessCapped:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $30.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessOneRounding:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessOneRounding:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.03
  definition result.operating_assets equals $21.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0099
  assertion result.family_business_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedUnlisted:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedUnlisted:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals false
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedPaidDirector:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedPaidDirector:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals false
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdDonationBusinessDeniedManagementCeased:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope TestExtremaduraIsdDonationBusinessDeniedManagementCeased:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals true
  definition result.service_years equals 5
  definition result.continuous_management_years equals 3
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.51
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals false
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```
