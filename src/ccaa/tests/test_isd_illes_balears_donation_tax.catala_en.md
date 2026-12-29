> Using Isd_illes_balears_donation_tax
> Using Isd_state_tariff_and_tax

# W8-IB-27 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB27_BalanceZero:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_BalanceZero:
  definition result.tax_after_bonuses equals $0.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_BalanceBelow:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_BalanceBelow:
  definition result.tax_after_bonuses equals -$0.01
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_BalanceAt:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_BalanceAt:
  definition result.tax_after_bonuses equals $0.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_BalanceAbove:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_BalanceAbove:
  definition result.tax_after_bonuses equals $0.01
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.01
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_GroupI:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_GroupI:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $100.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_GroupII:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_GroupII:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $100.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_GroupIII:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_GroupIII:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $60.00
  assertion result.net_tax = $40.00
  assertion result.tax_payable = $25.00

#[test]
declaration scope Test_W8IB27_GroupIV:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_GroupIV:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIV
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_OtherIII:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_OtherIII:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $35.00
  assertion result.net_tax = $65.00
  assertion result.tax_payable = $50.00

#[test]
declaration scope Test_W8IB27_NoElection:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_NoElection:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals false
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_NoDeedIII:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_NoDeedIII:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_OtherDeedIII:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_OtherDeedIII:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals false
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_FallbackI:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_FallbackI:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $30.00
  assertion result.net_tax = $70.00
  assertion result.tax_payable = $55.00

#[test]
declaration scope Test_W8IB27_FallbackII:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_FallbackII:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals false
  assertion result.regional_deduction = $30.00
  assertion result.net_tax = $70.00
  assertion result.tax_payable = $55.00

#[test]
declaration scope Test_W8IB27_SevenPercentZero:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_SevenPercentZero:
  definition result.tax_after_bonuses equals $0.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_SevenPercentBelow:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_SevenPercentBelow:
  definition result.tax_after_bonuses equals $69.99
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $69.99
  assertion result.tax_payable = $54.99

#[test]
declaration scope Test_W8IB27_SevenPercentAt:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_SevenPercentAt:
  definition result.tax_after_bonuses equals $70.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $70.00
  assertion result.tax_payable = $55.00

#[test]
declaration scope Test_W8IB27_SevenPercentAbove:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_SevenPercentAbove:
  definition result.tax_after_bonuses equals $70.01
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.01
  assertion result.net_tax = $70.00
  assertion result.tax_payable = $55.00

#[test]
declaration scope Test_W8IB27_MissingOrigin:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_MissingOrigin:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals true
  definition result.origin_proven equals false
  definition result.origin_in_deed equals true
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_Undocumented:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_Undocumented:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals true
  definition result.origin_proven equals true
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_Funds:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_Funds:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals true
  definition result.origin_proven equals true
  definition result.origin_in_deed equals true
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $60.00
  assertion result.net_tax = $40.00
  assertion result.tax_payable = $25.00

#[test]
declaration scope Test_W8IB27_FallbackBlocked:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_FallbackBlocked:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupI
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals true
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $85.00

#[test]
declaration scope Test_W8IB27_AfterState:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_AfterState:
  definition result.tax_after_bonuses equals $110.00
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $120.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$15.00

#[test]
declaration scope Test_W8IB27_SeparateRounding:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_W8IB27_SeparateRounding:
  definition result.tax_after_bonuses equals $0.10
  definition result.reduced_taxable_base equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $15.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.04
  assertion result.net_tax = $0.07
  assertion result.tax_payable = -$14.93
```
