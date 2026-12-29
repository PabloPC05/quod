> Using Isd_illes_balears_inheritance_tax

# W8-IB-16 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB16_AfterBonusesZero:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_AfterBonusesZero:
  definition result.tax_after_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $20.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$30.00

#[test]
declaration scope Test_W8IB16_AfterBonusesBelow:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_AfterBonusesBelow:
  definition result.tax_after_bonuses equals -$0.01
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $20.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$30.00

#[test]
declaration scope Test_W8IB16_AfterBonusesAt:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_AfterBonusesAt:
  definition result.tax_after_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $20.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$30.00

#[test]
declaration scope Test_W8IB16_AfterBonusesAbove:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_AfterBonusesAbove:
  definition result.tax_after_bonuses equals $0.01
  definition result.state_deductions equals $0.00
  definition result.partial_assessments equals $20.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $0.01
  assertion result.tax_payable = -$29.99

#[test]
declaration scope Test_W8IB16_BothCredits:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_BothCredits:
  definition result.tax_after_bonuses equals $100.00
  definition result.state_deductions equals $25.00
  definition result.partial_assessments equals $20.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $75.00
  assertion result.tax_payable = $45.00

#[test]
declaration scope Test_W8IB16_ExcessDeductions:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_ExcessDeductions:
  definition result.tax_after_bonuses equals $100.00
  definition result.state_deductions equals $125.00
  definition result.partial_assessments equals $20.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$30.00

#[test]
declaration scope Test_W8IB16_Refund:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_Refund:
  definition result.tax_after_bonuses equals $100.00
  definition result.state_deductions equals $25.00
  definition result.partial_assessments equals $70.00
  definition result.payments_on_account equals $10.00
  assertion result.net_tax = $75.00
  assertion result.tax_payable = -$5.00

#[test]
declaration scope Test_W8IB16_NoPayments:
  output result scope Isd_illes_balears_inheritance_tax.BalearicIslandsIsdInheritanceTax

scope Test_W8IB16_NoPayments:
  definition result.tax_after_bonuses equals $100.00
  definition result.state_deductions equals $25.00
  definition result.partial_assessments equals $0.00
  definition result.payments_on_account equals $0.00
  assertion result.net_tax = $75.00
  assertion result.tax_payable = $75.00
```
