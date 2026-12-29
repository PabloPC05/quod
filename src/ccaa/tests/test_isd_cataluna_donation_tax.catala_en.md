> Using Isd_cataluna_donation_tax

# W8-CT-35 — Pruebas del Coder

```catala
#[test]
declaration scope Ct35Liability0Below:
  output result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Ct35Liability0Below:
  definition result.tax_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Ct35Liability0At:
  output result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Ct35Liability0At:
  definition result.tax_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Ct35Liability0Above:
  output result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Ct35Liability0Above:
  definition result.tax_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01

#[test]
declaration scope Ct35State:
  output result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Ct35State:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $15.00
  definition result.state_deductions equals $10.00
  definition result.payments_on_account equals $35.00
  assertion result.net_tax = $75.00
  assertion result.tax_payable = $40.00

#[test]
declaration scope Ct35Refund:
  output result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Ct35Refund:
  definition result.tax_liability equals $100.00
  definition result.state_bonuses equals $80.00
  definition result.state_deductions equals $50.00
  definition result.payments_on_account equals $20.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$20.00
```
