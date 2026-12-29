> Using Isd_asturias_donation_business

# W8-AS-06 · Pruebas del Coder

## IsdAsturiasDonationFamilyBusiness

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As06RejectNegativeBusiness`.

```catala
declaration scope As06RejectNegativeBusiness:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06RejectNegativeBusiness:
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
  definition result.business_value equals -$0.01
  definition result.shares_transferred equals false
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
```

```catala
#[test]
declaration scope As06FamilyZero:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyZero:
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
declaration scope As06FamilyCent:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyCent:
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
declaration scope As06Direct:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Direct:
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
declaration scope As06Degree3:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Degree3:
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
declaration scope As06Degree4:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Degree4:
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
declaration scope As06Degree5:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Degree5:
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
declaration scope As06FamilyWithoutLocalBusiness:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyWithoutLocalBusiness:
  definition result.local_business equals false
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06FamilyWithoutWealthTaxExemption:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyWithoutWealthTaxExemption:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals false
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06FamilyWithoutDomicileKeptFiveYears:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyWithoutDomicileKeptFiveYears:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06FamilyWithoutNoSubstantialLoss:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyWithoutNoSubstantialLoss:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06FamilyWithoutRetentionMetFiveYears:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyWithoutRetentionMetFiveYears:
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
  definition result.retention_met_five_years equals false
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
declaration scope As06FamilyWithoutCollateralByBlood:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06FamilyWithoutCollateralByBlood:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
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
declaration scope As06OneThird:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06OneThird:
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
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $3.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $133.33
```

```catala
#[test]
declaration scope As06SingleRounding:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06SingleRounding:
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
  definition result.business_value equals $0.37
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $3.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06NoActiveAssets:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06NoActiveAssets:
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
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $1.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $3.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06AllActiveAssets:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06AllActiveAssets:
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
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $4.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $3.00
  definition result.non_passive_entity equals true
  assertion result.regional_business_reduction = $400.00
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As06RejectZeroEquity`.

```catala
declaration scope As06RejectZeroEquity:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06RejectZeroEquity:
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
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $0.00
  definition result.activity_debts equals $0.00
  definition result.net_equity equals $0.00
  definition result.non_passive_entity equals true
```

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As06RejectExcessShare`.

```catala
declaration scope As06RejectExcessShare:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06RejectExcessShare:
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
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $5.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $3.00
  definition result.non_passive_entity equals true
```

```catala
#[test]
declaration scope As06Passive:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Passive:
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
  definition result.non_passive_entity equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06PassiveShares:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06PassiveShares:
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
  definition result.shares_transferred equals true
  definition result.necessary_assets equals $2.00
  definition result.activity_debts equals $1.00
  definition result.net_equity equals $3.00
  definition result.non_passive_entity equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06Donor0:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Donor0:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 0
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06Donor64:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Donor64:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 64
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As06Donor65:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Donor65:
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
declaration scope As06Donor66:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06Donor66:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 66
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
declaration scope As06DisabledDonor:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06DisabledDonor:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 64
  definition result.permanent_total_or_greater_disability equals true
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
declaration scope As06NoCessation:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationFamilyBusiness

scope As06NoCessation:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.donor_completed_age equals 65
  definition result.permanent_total_or_greater_disability equals false
  definition result.donor_ceased_director_functions_and_remuneration equals false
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
  assertion result.regional_business_reduction = $0.00
```

## IsdAsturiasDonationEmployeeBusiness

```catala
#[test]
declaration scope As06Service0:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Service0:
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
declaration scope As06Service9:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Service9:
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
declaration scope As06Service10:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Service10:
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
declaration scope As06Service11:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Service11:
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
declaration scope As06Management0:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Management0:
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
declaration scope As06Management4:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Management4:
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
declaration scope As06Management5:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Management5:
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
declaration scope As06Management6:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06Management6:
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
declaration scope As06EmployeeWithoutUnrelated:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutUnrelated:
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
declaration scope As06EmployeeWithoutCurrentServiceContract:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutCurrentServiceContract:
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
declaration scope As06EmployeeWithoutManagementDutiesProven:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutManagementDutiesProven:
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
declaration scope As06EmployeeWithoutEffectiveNonPassiveActivity:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutEffectiveNonPassiveActivity:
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
declaration scope As06EmployeeWithoutStaffRetainedFiveYears:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutStaffRetainedFiveYears:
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
declaration scope As06EmployeeWithoutRetentionMetFiveYears:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutRetentionMetFiveYears:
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
declaration scope As06EmployeeWithoutLocalBusiness:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutLocalBusiness:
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
declaration scope As06EmployeeWithoutWealthTaxExemption:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutWealthTaxExemption:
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
declaration scope As06EmployeeWithoutDomicileKeptFiveYears:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutDomicileKeptFiveYears:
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
declaration scope As06EmployeeWithoutNoSubstantialLoss:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeWithoutNoSubstantialLoss:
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
declaration scope As06EmployeeDonor64:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeDonor64:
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
declaration scope As06EmployeeDonor65:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeDonor65:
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
declaration scope As06EmployeeDonor66:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeDonor66:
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
declaration scope As06EmployeeDisabledDonor:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeDisabledDonor:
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
declaration scope As06EmployeeNoCessation:
  output result scope Isd_asturias_donation_business.IsdAsturiasDonationEmployeeBusiness

scope As06EmployeeNoCessation:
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
