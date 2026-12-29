> Using Isd_cataluna_donation_protected

# W8-CT-29 — Pruebas del Coder

```catala
#[test]
declaration scope Ct29Value0Below:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29Value0Below:
  definition result.contribution equals -$0.01
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Ct29Value0At:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29Value0At:
  definition result.contribution equals $0.00
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Ct29Value0Above:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29Value0Above:
  definition result.contribution equals $0.01
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals true
  assertion result.protected_assets_reduction = $0.01
  assertion result.protected_assets_reduction_exact = 0.009

#[test]
declaration scope Ct29Subject:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29Subject:
  definition result.contribution equals $100.00
  definition result.employment_income_part equals $20.00
  definition result.protected_assets_formalities equals true
  assertion result.protected_assets_reduction = $72.00
  assertion result.protected_assets_reduction_exact = 72.0

#[test]
declaration scope Ct29Exhausted:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29Exhausted:
  definition result.contribution equals $100.00
  definition result.employment_income_part equals $100.00
  definition result.protected_assets_formalities equals true
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Ct29NegativeExcess:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29NegativeExcess:
  definition result.contribution equals $100.00
  definition result.employment_income_part equals $101.00
  definition result.protected_assets_formalities equals true
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0

#[test]
declaration scope Ct29NoFormalities:
  output result scope Isd_cataluna_donation_protected.CataloniaIsdDonationProtected

scope Ct29NoFormalities:
  definition result.contribution equals $100.00
  definition result.employment_income_part equals $0.00
  definition result.protected_assets_formalities equals false
  assertion result.protected_assets_reduction = $0.00
  assertion result.protected_assets_reduction_exact = 0.0
```
