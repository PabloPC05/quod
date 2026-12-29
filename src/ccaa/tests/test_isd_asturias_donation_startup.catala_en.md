> Using Isd_asturias_donation_startup
> Using Fiscal_types

# W8-AS-08 · Pruebas del Coder

## IsdAsturiasDonationStartup

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As08RejectNegativeInvestment`.

```catala
declaration scope As08RejectNegativeInvestment:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08RejectNegativeInvestment:
  definition result.investment_value equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As08RejectNegativeConsumption`.

```catala
declaration scope As08RejectNegativeConsumption:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08RejectNegativeConsumption:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals -$0.01
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
```

```catala
#[test]
declaration scope As08Zero:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Zero:
  definition result.investment_value equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Cent:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cent:
  definition result.investment_value equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope As08Cap120000Below:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cap120000Below:
  definition result.investment_value equals $119,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $113,999.99
```

```catala
#[test]
declaration scope As08Consumed120000Below:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Consumed120000Below:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $119,999.99
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope As08Cap120000At:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cap120000At:
  definition result.investment_value equals $120,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope As08Consumed120000At:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Consumed120000At:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $120,000.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Cap120000Above:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cap120000Above:
  definition result.investment_value equals $120,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope As08Consumed120000Above:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Consumed120000Above:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $120,000.01
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Cap180000Below:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cap180000Below:
  definition result.investment_value equals $179,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $170,999.99
```

```catala
#[test]
declaration scope As08Consumed180000Below:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Consumed180000Below:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $179,999.99
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope As08Cap180000At:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cap180000At:
  definition result.investment_value equals $180,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope As08Consumed180000At:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Consumed180000At:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $180,000.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Cap180000Above:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Cap180000Above:
  definition result.investment_value equals $180,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope As08Consumed180000Above:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Consumed180000Above:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $180,000.01
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WealthBelow:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WealthBelow:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.10
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08WealthAt:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WealthAt:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08WealthAbove:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WealthAbove:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.12
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08HigherDisability:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08HigherDisability:
  definition result.investment_value equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope As08MultipleTransfers:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08MultipleTransfers:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $115,000.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $4,750.00
```

```catala
#[test]
declaration scope As08Partners0:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Partners0:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 0
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Partners4:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Partners4:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 4
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08Partners5:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Partners5:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08Partners6:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Partners6:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 6
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Acquisition:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Acquisition:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals false
  definition result.partner_count equals 6
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08Investment20260830:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Investment20260830:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2026-08-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08Investment20260831:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Investment20260831:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2026-08-31|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08Investment20270227:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Investment20270227:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-27|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08Investment20270228:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Investment20270228:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As08Investment20270301:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08Investment20270301:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-03-01|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutQualifyingProject:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutQualifyingProject:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals false
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutLocalDomicile:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutLocalDomicile:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals false
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutPublicPurposeInTime:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutPublicPurposeInTime:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals false
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutEffectiveNonPassiveActivity:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutEffectiveNonPassiveActivity:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals false
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutFullTimeOutsideHireOneYear:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutFullTimeOutsideHireOneYear:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals false
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutLocalEmploymentAndDomicileRetained:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutLocalEmploymentAndDomicileRetained:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals false
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutRegisteredEntrepreneur:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutRegisteredEntrepreneur:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals false
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As08WithoutFullyApplied:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope As08WithoutFullyApplied:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $0.00
  definition result.fully_applied equals false
  assertion result.startup_reduction = $0.00
```
