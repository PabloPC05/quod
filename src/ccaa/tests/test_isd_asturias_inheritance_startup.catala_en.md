> Using Isd_asturias_inheritance_startup
> Using Fiscal_types

# W8-AS-05 · Pruebas del Coder

## IsdAsturiasInheritanceStartup

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As05RejectNegativeInvestment`.

```catala
declaration scope As05RejectNegativeInvestment:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05RejectNegativeInvestment:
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
  definition result.wealth_at_acceptance equals $0.00
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As05RejectNegativeConsumption`.

```catala
declaration scope As05RejectNegativeConsumption:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05RejectNegativeConsumption:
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
  definition result.wealth_at_acceptance equals $0.00
```

```catala
#[test]
declaration scope As05Zero:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Zero:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Cent:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cent:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope As05Cap120000Below:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cap120000Below:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $113,999.99
```

```catala
#[test]
declaration scope As05Consumed120000Below:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Consumed120000Below:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope As05Cap120000At:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cap120000At:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope As05Consumed120000At:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Consumed120000At:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Cap120000Above:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cap120000Above:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope As05Consumed120000Above:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Consumed120000Above:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Cap180000Below:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cap180000Below:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $170,999.99
```

```catala
#[test]
declaration scope As05Consumed180000Below:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Consumed180000Below:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope As05Cap180000At:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cap180000At:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope As05Consumed180000At:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Consumed180000At:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Cap180000Above:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Cap180000Above:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope As05Consumed180000Above:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Consumed180000Above:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WealthBelow:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WealthBelow:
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
  definition result.wealth_at_acceptance equals $402,678.10
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05WealthAt:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WealthAt:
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
  definition result.wealth_at_acceptance equals $402,678.11
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05WealthAbove:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WealthAbove:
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
  definition result.wealth_at_acceptance equals $402,678.12
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05HigherDisability:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05HigherDisability:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope As05MultipleTransfers:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05MultipleTransfers:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $4,750.00
```

```catala
#[test]
declaration scope As05Partners0:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Partners0:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Partners4:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Partners4:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05Partners5:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Partners5:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05Partners6:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Partners6:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Acquisition:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Acquisition:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05Investment20260830:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Investment20260830:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05Investment20260831:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Investment20260831:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05Investment20270227:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Investment20270227:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05Investment20270228:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Investment20270228:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope As05Investment20270301:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05Investment20270301:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutQualifyingProject:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutQualifyingProject:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutLocalDomicile:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutLocalDomicile:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutPublicPurposeInTime:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutPublicPurposeInTime:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutEffectiveNonPassiveActivity:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutEffectiveNonPassiveActivity:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutFullTimeOutsideHireOneYear:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutFullTimeOutsideHireOneYear:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutLocalEmploymentAndDomicileRetained:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutLocalEmploymentAndDomicileRetained:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope As05WithoutRegisteredEntrepreneur:
  output result scope Isd_asturias_inheritance_startup.IsdAsturiasInheritanceStartup

scope As05WithoutRegisteredEntrepreneur:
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
  definition result.wealth_at_acceptance equals $0.00
  assertion result.startup_reduction = $0.00
```
