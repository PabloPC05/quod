> Using Isd_cataluna_donation_tax

# W8-CT-35 · ISD 2026 · Cataluña · Donaciones · ingreso · Oracle

La cuota de donaciones no recibe la bonificación sucesoria. Se limita la cuota líquida a cero y se conserva el signo al descontar los anticipos.

```catala

#[test]
declaration scope Test_W8CT35_negative_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_negative_Oracle:
  definition result.tax_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion (result.net_tax = $0.00)
  assertion (result.tax_payable = $0.00)

#[test]
declaration scope Test_W8CT35_zero_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_zero_Oracle:
  definition result.tax_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion (result.net_tax = $0.00)
  assertion (result.tax_payable = $0.00)

#[test]
declaration scope Test_W8CT35_one_cent_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_one_cent_Oracle:
  definition result.tax_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion (result.net_tax = $0.01)
  assertion (result.tax_payable = $0.01)

#[test]
declaration scope Test_W8CT35_unchanged_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_unchanged_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  assertion (result.net_tax = $1,000.00)
  assertion (result.tax_payable = $1,000.00)

#[test]
declaration scope Test_W8CT35_all_items_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_all_items_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.state_deductions equals $40.00
  definition result.payments_on_account equals $50.00
  assertion (result.net_tax = $860.00)
  assertion (result.tax_payable = $810.00)

#[test]
declaration scope Test_W8CT35_exhausted_by_bonus_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_exhausted_by_bonus_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $1,100.00
  definition result.state_deductions equals $40.00
  definition result.payments_on_account equals $50.00
  assertion (result.net_tax = $0.00)
  assertion (result.tax_payable = -$50.00)

#[test]
declaration scope Test_W8CT35_exhausted_by_deduction_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_exhausted_by_deduction_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.state_deductions equals $950.00
  definition result.payments_on_account equals $50.00
  assertion (result.net_tax = $0.00)
  assertion (result.tax_payable = -$50.00)

#[test]
declaration scope Test_W8CT35_exact_payment_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_exact_payment_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.state_deductions equals $40.00
  definition result.payments_on_account equals $860.00
  assertion (result.net_tax = $860.00)
  assertion (result.tax_payable = $0.00)

#[test]
declaration scope Test_W8CT35_excess_payment_Oracle:
  result scope Isd_cataluna_donation_tax.CataloniaIsdDonationTax

scope Test_W8CT35_excess_payment_Oracle:
  definition result.tax_liability equals $1,000.00
  definition result.state_bonuses equals $100.00
  definition result.state_deductions equals $40.00
  definition result.payments_on_account equals $860.01
  assertion (result.net_tax = $860.00)
  assertion (result.tax_payable = -$0.01)
```
