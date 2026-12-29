> Using Isd_illes_balears_donation_home
> Using Fiscal_types

# W8-IB-23 · ISD 2026 · Illes Balears · Donaciones · vivienda y patrimonio protegido

Arts. 48 a 50. El mayor valor real o declarado determina el acceso, y el art. 48 toma el real para la reducción. En dinero se descuenta lo consumido por otros ascendientes y se comprueba el vencimiento del 28 de febrero de 2027.

Las bandas de discapacidad representan los cortes del 33 % y del 65 %. Solo se dispensa el requisito de primera vivienda. La presentación o regularización en un mes no forma parte de estas salidas. Como control documental, para un incumplimiento el 2 de noviembre de 2026, ese día y el 1 y 2 de diciembre están en plazo. El 3 de diciembre queda fuera.

```catala
#[test]
declaration scope Test_IB23_RealNegative_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_RealNegative_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals -$0.01
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_RealZero_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_RealZero_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $0.00
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_RealCent_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_RealCent_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $0.01
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.01
  assertion result.home_reduction_exact = 0.01
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_RealBelow_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_RealBelow_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.19
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $270,151.19
  assertion result.home_reduction_exact = 270151.19
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_RealAt_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_RealAt_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $270,151.20
  assertion result.home_reduction_exact = 270151.20
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_RealAbove_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_RealAbove_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.21
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_DeclaredZero_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_DeclaredZero_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashDeclaredZero_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashDeclaredZero_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_DeclaredBelow_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_DeclaredBelow_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.19
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashDeclaredBelow_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashDeclaredBelow_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.19
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_DeclaredAt_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_DeclaredAt_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.20
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashDeclaredAt_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashDeclaredAt_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.20
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_DeclaredAbove_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_DeclaredAbove_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.21
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashDeclaredAbove_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashDeclaredAbove_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $270,151.21
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_LaterHome_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_LaterHome_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_MentalBelow33_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_MentalBelow33_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals true
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_MentalAt33_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_MentalAt33_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.mental_disability equals true
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PhysicalBelow65_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PhysicalBelow65_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PhysicalAt65_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PhysicalAt65_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_Family_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_Family_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PartialOwnership_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PartialOwnership_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals false
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_SecondResidence_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_SecondResidence_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals false
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_NotDescendant_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_NotDescendant_Oracle:
  definition result.descendant equals false
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_NoOption_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_NoOption_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_ProtectedAssets_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_ProtectedAssets_Oracle:
  definition result.descendant equals false
  definition result.real_home_value equals $0.00
  definition result.declared_value equals $0.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $100.07
  definition result.protected_option equals true
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $99.07
  assertion result.protected_assets_reduction_exact = 99.0693
```

```catala
#[test]
declaration scope Test_IB23_ProtectedInsteadOfProperty_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_ProtectedInsteadOfProperty_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $10,000.00
  definition result.protected_option equals true
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $9,900.00
  assertion result.protected_assets_reduction_exact = 9900.0
```

```catala
#[test]
declaration scope Test_IB23_PropertyOnly_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PropertyOnly_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals false
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $0.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $50,000.00
  definition result.protected_option equals false
  definition result.property_option equals true
  assertion result.home_reduction = $200,000.00
  assertion result.home_reduction_exact = 200000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PurchaseSameDay_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PurchaseSameDay_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2026-08-31|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PurchaseBeforeLimit_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PurchaseBeforeLimit_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-27|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PurchaseAtLimit_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PurchaseAtLimit_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PurchaseLate_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PurchaseLate_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-03-01|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_Undocumented_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_Undocumented_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals false
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashLaterHome_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashLaterHome_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashMentalAt33_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashMentalAt33_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition result.mental_disability equals true
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashFamily_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashFamily_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals false
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $50,000.00
  assertion result.home_reduction_exact = 50000.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashNotHabitual_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashNotHabitual_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $200,000.00
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals false
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals true
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_CashRealAbove_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_CashRealAbove_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.21
  definition result.declared_value equals $200,000.00
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $0.00
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PriorBelow_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PriorBelow_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $270,151.20
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $270,151.19
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.01
  assertion result.home_reduction_exact = 0.01
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PriorAt_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PriorAt_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $270,151.20
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $270,151.20
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB23_PriorAbove_Oracle:
  output result scope Isd_illes_balears_donation_home.BalearicIslandsIsdDonationHome

scope Test_IB23_PriorAbove_Oracle:
  definition result.descendant equals true
  definition result.real_home_value equals $270,151.20
  definition result.declared_value equals $270,151.20
  definition result.first_home equals true
  definition result.main_residence equals true
  definition result.full_ownership equals true
  definition result.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition result.mental_disability equals false
  definition result.eligible_family equals false
  definition result.cash_gift equals true
  definition result.documented_purpose equals true
  definition result.eligible_cash equals $50,000.00
  definition result.prior_eligible_cash equals $270,151.21
  definition result.deed_date equals |2026-08-31|
  definition result.purchase_date equals |2027-02-28|
  definition result.protected_assets_value equals $0.00
  definition result.protected_option equals false
  definition result.property_option equals false
  assertion result.home_reduction = $0.00
  assertion result.home_reduction_exact = 0.0
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```
