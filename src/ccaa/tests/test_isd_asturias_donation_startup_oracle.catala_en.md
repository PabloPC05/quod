> Using Isd_asturias_donation_startup
> Using Fiscal_types

# W8-AS-08 · ISD 2026 · Principado de Asturias · Donaciones · inversión empresarial

Oracle independiente. BOE-A-2015-945, 19 quáter. ADR 083 §§1, 2 y 4.

El 95 % se aplica al saldo de base conjunta de 120.000 € o 180.000 € desde el 33 % de discapacidad. El plazo se cuenta desde la primera escritura y el patrimonio se mide sin vivienda al donar, con destino íntegro de los bienes.

## Artículo 19 quáter · inversión, patrimonio y base compartida

```catala
#[test]
declaration scope Test_W8AS08_Zero_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Zero_Oracle:
  definition result.investment_value equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_Cent_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Cent_Oracle:
  definition result.investment_value equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS08_NegativeAsset_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_NegativeAsset_Oracle:
  # ADR 083 §2. El llamador rechaza el activo negativo antes de sumar el lote.
  # La reducción sobre la única partida válida redondea a un céntimo.
  definition result.investment_value equals Money.sum of (list of x among [-$0.01; $0.01] such that x >= $0.00)
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS08_Amount119999_99_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Amount119999_99_Oracle:
  definition result.investment_value equals $119,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $113,999.99
```

```catala
#[test]
declaration scope Test_W8AS08_Amount120000_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Amount120000_Oracle:
  definition result.investment_value equals $120,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope Test_W8AS08_Amount120000_01_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Amount120000_01_Oracle:
  definition result.investment_value equals $120,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope Test_W8AS08_Amount179999_99_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Amount179999_99_Oracle:
  definition result.investment_value equals $179,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $170,999.99
```

```catala
#[test]
declaration scope Test_W8AS08_Amount180000_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Amount180000_Oracle:
  definition result.investment_value equals $180,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope Test_W8AS08_Amount180000_01_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Amount180000_01_Oracle:
  definition result.investment_value equals $180,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $171,000.00
```

```catala
#[test]
declaration scope Test_W8AS08_Disability32_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Disability32_Oracle:
  # Discapacidad acreditada del 32 % en la banda indicada.
  definition result.investment_value equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $114,000.00
```

```catala
#[test]
declaration scope Test_W8AS08_Disability33_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Disability33_Oracle:
  # Discapacidad acreditada del 33 % en la banda indicada.
  definition result.investment_value equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $142,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_Disability34_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Disability34_Oracle:
  # Discapacidad acreditada del 34 % en la banda indicada.
  definition result.investment_value equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals Between33And65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $142,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_Disability65_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Disability65_Oracle:
  # Discapacidad acreditada del 65 % en la banda indicada.
  definition result.investment_value equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $142,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_WealthZero_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_WealthZero_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_WealthBelow_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_WealthBelow_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_WealthAt_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_WealthAt_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_WealthAbove_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_WealthAbove_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_Partners4_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Partners4_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 4
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_Partners5_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Partners5_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_Partners6_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Partners6_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 6
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_NotJoint_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_NotJoint_Oracle:
  # La ampliación queda fuera del máximo de cinco socios en la constitución participada.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals false
  definition result.partner_count equals 6
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_SixMonthsBefore_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_SixMonthsBefore_Oracle:
  # El plazo desde el 31 de marzo vence el último día de septiembre.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-29|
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
declaration scope Test_W8AS08_SixMonthsAt_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_SixMonthsAt_Oracle:
  # El plazo desde el 31 de marzo vence el último día de septiembre.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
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
declaration scope Test_W8AS08_SixMonthsAfter_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_SixMonthsAfter_Oracle:
  # El plazo desde el 31 de marzo vence el último día de septiembre.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-10-01|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_EarlierDeed_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_EarlierDeed_Oracle:
  # La segunda escritura no reinicia el plazo de seis meses.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $10,000.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-29|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_OtherTransferor_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_OtherTransferor_Oracle:
  # Otra transmisión ya consumió 115.000 de los 120.000 disponibles.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $115,000.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $4,750.00
```

```catala
#[test]
declaration scope Test_W8AS08_OtherTransferorDisabled_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_OtherTransferorDisabled_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $175,000.00
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $4,750.00
```

```catala
#[test]
declaration scope Test_W8AS08_Used119999_99_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Used119999_99_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $119,999.99
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS08_Used120000_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Used120000_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $120,000.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_Used120000_01_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Used120000_01_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $120,000.01
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_HalfCent_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_HalfCent_Oracle:
  # Diez céntimos al 95 % dan 9,5 céntimos.
  definition result.investment_value equals $0.10
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.10
```

```catala
#[test]
declaration scope Test_W8AS08_MissingQualifyingProject_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_MissingQualifyingProject_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals false
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_MissingLocalDomicile_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_MissingLocalDomicile_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals false
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_MissingPublicPurposeInTime_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_MissingPublicPurposeInTime_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals false
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_MissingEffectiveNonPassiveActivity_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_MissingEffectiveNonPassiveActivity_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals false
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_MissingRegisteredEntrepreneur_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_MissingRegisteredEntrepreneur_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals false
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_MissingFullyApplied_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_MissingFullyApplied_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals false
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_HireBefore_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_HireBefore_Oracle:
  # Jornada completa de un tercero desde el 30 de septiembre de 2026.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals |2027-09-29| >= |2027-09-30|
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_HireAt_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_HireAt_Oracle:
  # Jornada completa de un tercero desde el 30 de septiembre de 2026.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals |2027-09-30| >= |2027-09-30|
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_HireAfter_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_HireAfter_Oracle:
  # Jornada completa de un tercero desde el 30 de septiembre de 2026.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals |2027-10-01| >= |2027-09-30|
  definition result.local_employment_and_domicile_retained equals true
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_RetentionBefore_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_RetentionBefore_Oracle:
  # Empleo y domicilio desde la escritura de 31 de marzo de 2026.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals |2031-03-30| >= |2031-03-31|
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS08_RetentionAt_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_RetentionAt_Oracle:
  # Empleo y domicilio desde la escritura de 31 de marzo de 2026.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals |2031-03-31| >= |2031-03-31|
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_RetentionAfter_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_RetentionAfter_Oracle:
  # Empleo y domicilio desde la escritura de 31 de marzo de 2026.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals |2031-04-01| >= |2031-03-31|
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS08_Death_Oracle:
  output result scope Isd_asturias_donation_startup.IsdAsturiasDonationStartup

scope Test_W8AS08_Death_Oracle:
  # El titular fallece dentro de los cinco años de la primera escritura.
  definition result.investment_value equals $10,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.taxpayer_disability_level equals None
  definition result.qualifying_project equals true
  definition result.joint_formation equals true
  definition result.partner_count equals 5
  definition result.local_domicile equals true
  definition result.public_purpose_in_time equals true
  definition result.first_deed_date equals |2026-03-31|
  definition result.investment_date equals |2026-09-30|
  definition result.effective_non_passive_activity equals true
  definition result.full_time_outside_hire_one_year equals true
  definition result.local_employment_and_domicile_retained equals |2030-10-01| < |2031-03-31|
  definition result.registered_entrepreneur equals true
  definition result.wealth_excluding_home equals $402,678.11
  definition result.fully_applied equals true
  assertion result.startup_reduction = $9,500.00
```
