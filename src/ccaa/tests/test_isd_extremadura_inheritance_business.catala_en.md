> Using Isd_extremadura_inheritance_business
> Using Isd_state_tariff_and_tax

# W8-EX-05 — Pruebas del Coder

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessBusinessBelow:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessBusinessBelow:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.00
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessBusinessAt:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessBusinessAt:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.00
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessBusinessAbove:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessBusinessAbove:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0099
  assertion result.family_business_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessServiceYears0:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessServiceYears0:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessServiceYears4:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessServiceYears4:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessServiceYears5:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessServiceYears5:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessServiceYears6:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessServiceYears6:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears0:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears0:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears2:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears2:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears3:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears3:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears4:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessContinuousManagementYears4:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessNoContract:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessNoContract:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessPartner:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessPartner:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedAdjudicated:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedAdjudicated:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedWealthExemption:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedWealthExemption:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedRetainedOrDeath:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedRetainedOrDeath:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedFiscalDomicileMaintained:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedFiscalDomicileMaintained:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedOptionValid:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedOptionValid:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedPaymentValid:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedPaymentValid:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedBusinessOrSharesElected:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedBusinessOrSharesElected:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals false
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessExtension:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessExtension:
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
  definition result.special_relationship equals true
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedActiveBusiness:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedActiveBusiness:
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
  definition result.special_relationship equals false
  definition result.active_business equals false
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals false
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessIndividualShareZero:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessIndividualShareZero:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessIndividualShareBelow:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessIndividualShareBelow:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessIndividualShareAt:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessIndividualShareAt:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessIndividualShareAbove:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessIndividualShareAbove:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessFamilyShareZero:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessFamilyShareZero:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessFamilyShareBelow:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessFamilyShareBelow:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessFamilyShareAt:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessFamilyShareAt:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessFamilyShareAbove:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessFamilyShareAbove:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareZero:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareZero:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareBelow:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareBelow:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareAt:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareAt:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareAbove:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDirectionIncomeShareAbove:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareZero:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareZero:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareBelow:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareBelow:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareAt:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareAt:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareAbove:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessAcquirerFamilyShareAbove:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 59.4
  assertion result.family_business_reduction = $59.40
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessNoEquity:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessNoEquity:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessNegativeEquity:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessNegativeEquity:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessExcessDebt:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessExcessDebt:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessCapped:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessCapped:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 99.0
  assertion result.family_business_reduction = $99.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessOneRounding:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessOneRounding:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0099
  assertion result.family_business_reduction = $0.01
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedUnlisted:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedUnlisted:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedPaidDirector:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedPaidDirector:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals true
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```

```catala
#[test]
declaration scope TestExtremaduraIsdInheritanceBusinessDeniedRegisteredOfficeMaintained:
  output result scope Isd_extremadura_inheritance_business.ExtremaduraIsdInheritanceBusiness

scope TestExtremaduraIsdInheritanceBusinessDeniedRegisteredOfficeMaintained:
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
  definition result.special_relationship equals false
  definition result.active_business equals true
  definition result.registered_office_maintained equals false
  definition result.shares_acquired equals true
  definition result.business_or_shares_elected equals true
  assertion result.family_business_reduction_exact = 0.0
  assertion result.family_business_reduction = $0.00
```
