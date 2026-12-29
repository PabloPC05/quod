> Using Isd_aragon_donation_tax
> Using Isd_state_tariff_and_tax

# W8-AR-18 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdDonationTax_AmountZero:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_AmountZero:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdDonationTax_AmountBelow:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_AmountBelow:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals -$0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdDonationTax_AmountAt:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_AmountAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdDonationTax_AmountAbove:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_AmountAbove:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01

#[test]
declaration scope Test_AragonIsdDonationTax_NoTheory:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_NoTheory:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdDonationTax_NoCurrent:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_NoCurrent:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdDonationTax_Correction:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Correction:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $2,000.00
  definition result.gross_tax equals $80.00
  definition result.multiplier_coefficient equals 1.2
  definition result.theoretical_liability equals $90.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $45.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $45.00
  assertion result.tax_payable = $45.00

#[test]
declaration scope Test_AragonIsdDonationTax_Prepayments:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Prepayments:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $15.00
  definition result.state_deductions equals $20.00
  definition result.payments_on_account equals $75.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $65.00
  assertion result.tax_payable = -$10.00

#[test]
declaration scope Test_AragonIsdDonationTax_Floor:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Floor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $150.00
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$1.00

#[test]
declaration scope Test_AragonIsdDonationTax_GroupI:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_GroupI:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdDonationTax_Remaining:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Remaining:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $20.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdDonationTax_Fractions:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Fractions:
  definition result.reduced_taxable_base equals $2.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.67
  assertion result.regional_bonus_amount = $0.66
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01

#[test]
declaration scope Test_AragonIsdDonationTax_CapZero:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_CapZero:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdDonationTax_CapBelow:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_CapBelow:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $499,999.99
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdDonationTax_CapAt:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_CapAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdDonationTax_CapAbove:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_CapAbove:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $500,000.01
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdDonationTax_History0:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_History0:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.01
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdDonationTax_History4:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_History4:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.01
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdDonationTax_History5:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_History5:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.01
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdDonationTax_History6:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_History6:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdDonationTax_NoCap:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_NoCap:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.taxable_base equals $600,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdDonationTax_Late:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Late:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.taxable_base equals $0.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdDonationTax_Agreement:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_Agreement:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $100.00
  definition result.prior_gift_values equals $2.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals true
  definition result.succession_agreement_base equals $499,999.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdDonationTax_AgreementAt:
  output result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTax_AgreementAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $600,000.00
  definition result.prior_gift_values equals $1.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals true
  definition result.succession_agreement_base equals $499,999.00
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
```
