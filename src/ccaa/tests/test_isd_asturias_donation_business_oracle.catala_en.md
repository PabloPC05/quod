> Using Isd_asturias_donation_business

# W8-AS-06 · ISD 2026 · Principado de Asturias · Donaciones · empresa familiar o sin parentesco

Oracle independiente. BOE-A-2015-945, 19, 19 ter. ADR 083 §§1, 2 y 4.

La donación familiar aplica el 4 % sobre el valor afecto, con prorrateo en participaciones y patrimonio neto cero solo sin participaciones. Tanto la vía familiar como la laboral exigen edad o incapacidad y cese.

## Artículo 19 · reducción propia sobre el valor familiar

```catala
#[test]
declaration scope Test_W8AS06_Zero_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Zero_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $0.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Cent_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Cent_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $0.01
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_NegativeAsset_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_NegativeAsset_Oracle:
  # ADR 083 §2. El llamador rechaza el activo negativo antes de sumar el lote.
  # La reducción sobre la única partida válida redondea a un céntimo.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals Money.sum of (list of x among [-$0.01; $0.13] such that x >= $0.00)
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS06_Direct_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Direct_Oracle:
  # El 4 % se calcula sobre 10.000 aunque ya se haya aplicado la reducción estatal.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_Degree3_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Degree3_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_Degree4_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Degree4_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_Degree5_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Degree5_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 5
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Affinity_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Affinity_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_MissingLocalBusiness_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_MissingLocalBusiness_Oracle:
  definition result.local_business equals false
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_MissingWealthTaxExemption_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_MissingWealthTaxExemption_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals false
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_MissingDomicileKeptFiveYears_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_MissingDomicileKeptFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_MissingNoSubstantialLoss_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_MissingNoSubstantialLoss_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_RetentionBefore_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_RetentionBefore_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2031-06-29| >= |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_RetentionAt_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_RetentionAt_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2031-06-30| >= |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_RetentionAfter_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_RetentionAfter_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2031-07-01| >= |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_FamilyDeath_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FamilyDeath_Oracle:
  # El adquirente fallece antes del quinto aniversario. Se mantiene el domicilio.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2029-05-01| < |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_FamilyAge64_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FamilyAge64_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 64
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_FamilyAge64Disabled_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FamilyAge64Disabled_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 64
  definition result.permanent_total_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_FamilyAge66_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FamilyAge66_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 66
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_FamilyAge65Disabled_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FamilyAge65Disabled_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_FamilyAgeStillDirector_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FamilyAgeStillDirector_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Passive_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_Passive_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_AffectedShares_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_AffectedShares_Oracle:
  # 10.000 × (8.500 − 2.500) / 10.000 × 4 %.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $8,500.00
  definition result.activity_debts equals $2,500.00
  definition result.net_equity equals $10,000.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $240.00
```

```catala
#[test]
declaration scope Test_W8AS06_PassiveShares_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_PassiveShares_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $8,500.00
  definition result.activity_debts equals $2,500.00
  definition result.net_equity equals $10,000.00
  definition result.non_passive_entity equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_FullyAffected_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_FullyAffected_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $12,500.00
  definition result.activity_debts equals $2,500.00
  definition result.net_equity equals $10,000.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS06_NoAffectedValue_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_NoAffectedValue_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $2,500.00
  definition result.activity_debts equals $2,500.00
  definition result.net_equity equals $10,000.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_RecurringRatio_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_RecurringRatio_Oracle:
  # 10.000,13 × 1/3 × 4 % da 133,335066… antes del redondeo.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.13
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $2,000.00
  definition result.activity_debts equals $1,000.00
  definition result.net_equity equals $3,000.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $133.34
```

```catala
#[test]
declaration scope Test_W8AS06_SoleProprietor_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope Test_W8AS06_SoleProprietor_Oracle:
  # Sin participaciones se toma el valor del negocio y no hay cociente.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

## Artículo 19 ter · adquisición por persona sin parentesco

```catala
#[test]
declaration scope Test_W8AS06_Service0_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Service0_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 0
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Service9_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Service9_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 9
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Service10_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Service10_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_Service11_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Service11_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 11
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_Management0_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Management0_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 0
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Management4_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Management4_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_Management5_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Management5_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_Management6_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_Management6_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 6
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeCent_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeCent_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $0.01
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeZero_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeZero_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $0.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutLocalBusiness_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutLocalBusiness_Oracle:
  definition result.local_business equals false
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutWealthTaxExemption_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutWealthTaxExemption_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals false
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutDomicileKeptFiveYears_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutDomicileKeptFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutNoSubstantialLoss_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutNoSubstantialLoss_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutUnrelated_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutUnrelated_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals false
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutCurrentServiceContract_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutCurrentServiceContract_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutManagementDutiesProven_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutManagementDutiesProven_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals false
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutEffectiveNonPassiveActivity_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutEffectiveNonPassiveActivity_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals false
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutStaffRetainedFiveYears_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutStaffRetainedFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals false
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeWithoutRetentionMetFiveYears_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeWithoutRetentionMetFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals false
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeAge64_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeAge64_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 64
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeAge64Disabled_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeAge64Disabled_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 64
  definition result.permanent_total_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeAge66_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeAge66_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 66
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeAge65Disabled_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeAge65Disabled_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals true
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS06_EmployeeAgeStillDirector_Oracle:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope Test_W8AS06_EmployeeAgeStillDirector_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals false
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```
