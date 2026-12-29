> Using Isd_extremadura_donation_business
> Using Isd_state_tariff_and_tax

# W8-EX-10 · ISD 2026 · Extremadura · Donaciones · negocio y participaciones · Oracle

Arts. 25, 27 y 32. Se distingue el cese de actividad del cese de dirección y se comprueba la alternativa por incapacidad. El 99 % se aplica a la porción afecta. Las participaciones familiares ya incluyen solo los grados admisibles. Se prueba el tercer grado con el grupo III y el acceso laboral separado del IV.

```catala
#[test]
declaration scope Test_W8EX10_BusinessNegative_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_BusinessNegative_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals (-$0.01)
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_BusinessZero_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_BusinessZero_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_BusinessCent_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_BusinessCent_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.01
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0099
```

```catala
#[test]
declaration scope Test_W8EX10_BusinessExact_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_BusinessExact_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_BusinessFraction_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_BusinessFraction_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.51
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.50
  assertion result.family_business_reduction_exact = 99.5049
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_adjudicated_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_adjudicated_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals false
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_wealth_exemption_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_wealth_exemption_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals false
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_retained_or_death_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_retained_or_death_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals false
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_fiscal_domicile_maintained_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_fiscal_domicile_maintained_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals false
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_option_valid_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_option_valid_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals false
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_payment_valid_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_payment_valid_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals false
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Missing_business_or_shares_elected_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Missing_business_or_shares_elected_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals false
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Partner_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Partner_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals true
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_NoContract_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_NoContract_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_service_years0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_service_years0_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_service_years4_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_service_years4_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_service_years5_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_service_years5_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_service_years6_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_service_years6_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_continuous_management_years0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_continuous_management_years0_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_continuous_management_years2_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_continuous_management_years2_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_continuous_management_years3_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_continuous_management_years3_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_Employee_continuous_management_years4_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Employee_continuous_management_years4_Oracle:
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
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesEmployee_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesEmployee_Oracle:
  definition result.relationship_group equals GroupIV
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
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_SharesShortService_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesShortService_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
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
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesShortManagement_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesShortManagement_Oracle:
  definition result.relationship_group equals GroupIV
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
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
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesNetAssets_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesNetAssets_Oracle:
  # 100 × (80 − 20) / 100 × 0,99 = 59,40.
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_SharesZeroEquity_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesZeroEquity_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $0.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesNegativeEquity_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesNegativeEquity_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals (-$0.01)
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesNoEquityInUse_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesNoEquityInUse_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $80.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesExcessDebt_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesExcessDebt_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $81.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesCapped_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesCapped_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $130.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesRoundingCent_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesRoundingCent_Oracle:
  # 1,04 × 1/3 × 0,99 = 0,3432. Redondear el tercio antes de aplicar el 99 % produciría 0,35.
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $1.04
  definition result.operating_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.34
  assertion result.family_business_reduction_exact = 0.3432
```

```catala
#[test]
declaration scope Test_W8EX10_SharesSingleRounding_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesSingleRounding_Oracle:
  # 0,05 × 1/3 × 0,99 = 0,0165.
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.05
  definition result.operating_assets equals $1.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $3.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.02
  assertion result.family_business_reduction_exact = 0.0165
```

```catala
#[test]
declaration scope Test_W8EX10_SharesMissing_unlisted_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesMissing_unlisted_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals false
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesMissing_paid_director_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesMissing_paid_director_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals false
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesMissing_fiscal_domicile_maintained_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesMissing_fiscal_domicile_maintained_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals false
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesMissing_retained_or_death_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesMissing_retained_or_death_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals false
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesMissing_wealth_exemption_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesMissing_wealth_exemption_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals false
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_individual_share0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_individual_share0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_individual_share499_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_individual_share499_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_individual_share500_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_individual_share500_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_individual_share501_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_individual_share501_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_family_share0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_family_share0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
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
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_family_share1999_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_family_share1999_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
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
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_family_share2000_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_family_share2000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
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
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_family_share2001_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_family_share2001_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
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
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_direction_income_share0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_direction_income_share0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_direction_income_share4999_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_direction_income_share4999_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_direction_income_share5000_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_direction_income_share5000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_direction_income_share5001_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_direction_income_share5001_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_acquirer_family_share0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_acquirer_family_share0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.0
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_acquirer_family_share4999_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_acquirer_family_share4999_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.4999
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_acquirer_family_share5000_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_acquirer_family_share5000_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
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
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_Shares_acquirer_family_share5001_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Shares_acquirer_family_share5001_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5001
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_DonorAge0_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_DonorAge0_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_DonorAge64_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_DonorAge64_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_DonorAge65_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_DonorAge65_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_DonorAge66_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_DonorAge66_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 66
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_Incapacity_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_Incapacity_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals true
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesIncapacity_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesIncapacity_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals true
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $59.40
  assertion result.family_business_reduction_exact = 59.4
```

```catala
#[test]
declaration scope Test_W8EX10_SharesYoungDonor_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesYoungDonor_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 64
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_StillEarning_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_StillEarning_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals false
  definition result.management_ceased equals true
  definition result.value_preserved equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_ValueLoss_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_ValueLoss_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $100.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals true
  definition result.value_preserved equals false
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8EX10_SharesStillManaging_Oracle:
  output result scope Isd_extremadura_donation_business.ExtremaduraIsdDonationBusiness

scope Test_W8EX10_SharesStillManaging_Oracle:
  definition result.relationship_group equals GroupIII
  definition result.equivalent_spouse equals false
  definition result.exempt_business_value equals $0.00
  definition result.adjudicated equals true
  definition result.wealth_exemption equals true
  definition result.retained_or_death equals true
  definition result.fiscal_domicile_maintained equals true
  definition result.current_contract equals false
  definition result.service_years equals 0
  definition result.continuous_management_years equals 0
  definition result.option_valid equals true
  definition result.payment_valid equals true
  definition result.unlisted equals true
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.1
  definition result.paid_director equals true
  definition result.direction_income_share equals 0.5001
  definition result.acquirer_family_share equals 0.5
  definition result.donor_age equals 65
  definition result.donor_incapacitated equals false
  definition result.income_ceased equals true
  definition result.management_ceased equals false
  definition result.value_preserved equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```
