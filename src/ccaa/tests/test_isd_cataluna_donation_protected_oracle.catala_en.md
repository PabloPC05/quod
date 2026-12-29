> Using Isd_cataluna_donation_protected

# W8-CT-29 · ISD 2026 · Cataluña · Donaciones · patrimonio protegido · Oracle

El 90 % recae sobre el exceso sujeto a ISD una vez separada la parte del trabajo (art. 632-22).

```catala

#[test]
declaration scope Test_W8CT29_contribution_0_below_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_contribution_0_below_Oracle:
  definition result.contribution equals -$0.01
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $0.00)
  assertion (result.protected_assets_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT29_contribution_0_at_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_contribution_0_at_Oracle:
  definition result.contribution equals $0.00
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $0.00)
  assertion (result.protected_assets_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT29_contribution_0_above_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_contribution_0_above_Oracle:
  definition result.contribution equals $0.01
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $0.01)
  assertion (result.protected_assets_reduction_exact = 0.009)

#[test]
declaration scope Test_W8CT29_state_protected_assets_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_state_protected_assets_Oracle:
  definition result.contribution equals $1,000.00
  definition result.employment_income_part equals $300.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $630.00)
  assertion (result.protected_assets_reduction_exact = 630.0)

#[test]
declaration scope Test_W8CT29_catalan_protected_assets_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_catalan_protected_assets_Oracle:
  definition result.contribution equals $1,000.00
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $900.00)
  assertion (result.protected_assets_reduction_exact = 900.0)

#[test]
declaration scope Test_W8CT29_contribution_300_below_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_contribution_300_below_Oracle:
  definition result.contribution equals $299.99
  definition result.employment_income_part equals $300.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $0.00)
  assertion (result.protected_assets_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT29_contribution_300_at_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_contribution_300_at_Oracle:
  definition result.contribution equals $300.00
  definition result.employment_income_part equals $300.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $0.00)
  assertion (result.protected_assets_reduction_exact = 0.0)

#[test]
declaration scope Test_W8CT29_contribution_300_above_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_contribution_300_above_Oracle:
  definition result.contribution equals $300.01
  definition result.employment_income_part equals $300.00
  definition result.protected_assets_formalities equals true
  assertion (result.protected_assets_reduction = $0.01)
  assertion (result.protected_assets_reduction_exact = 0.009)

#[test]
declaration scope Test_W8CT29_protected_assets_formalities_fails_Oracle:
  result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Test_W8CT29_protected_assets_formalities_fails_Oracle:
  definition result.contribution equals $1,000.00
  definition result.employment_income_part equals $300.00
  definition result.protected_assets_formalities equals false
  assertion (result.protected_assets_reduction = $0.00)
  assertion (result.protected_assets_reduction_exact = 0.0)
```
