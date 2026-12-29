> Using Isd_aragon_donation_tax
> Using Isd_state_tariff_and_tax

# W8-AR-18 · ISD 2026 · Aragón · Donaciones · cuota estatal y bonificaciones · Oracle

Para el grupo II se suma la adquisición actual a las donaciones de cinco años ya agregadas y se incluye la igualdad en 500.000 €. Para el grupo I se comprueba la presentación voluntaria sin ese límite. El pacto de presente aporta su propia base.

## Cuota teórica, prorrata y saldo firmado

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxNoBenefits_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxNoBenefits_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxProrated_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxProrated_Oracle:
  definition result.reduced_taxable_base equals $2,500.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $250.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $250.00
  assertion result.tax_payable = $250.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxCoefficient_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxCoefficient_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.25
  definition result.theoretical_liability equals $1,250.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,250.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,250.00
  assertion result.tax_payable = $1,250.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxStateRelief_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxStateRelief_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $200.00
  definition result.state_deductions equals $100.00
  definition result.payments_on_account equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $600.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxFloor_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxFloor_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $1,100.00
  definition result.payments_on_account equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$100.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxOverpayment_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxOverpayment_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $1,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = -$0.01
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxZeroDivisor_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxZeroCurrent_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxZeroCurrent_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxNoTheoreticalBase_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxNoTheoreticalBase_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxStateBonusExhausted_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxStateBonusExhausted_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxNegativeDivisor_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxNegativeDivisor_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals -$0.01
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxCent_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxCent_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxGroupI_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxGroupI_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxGroupIRounding_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxGroupIRounding_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $100.49
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.49
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $100.49
  assertion result.regional_bonus_amount = $99.49
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxProratedGroupI_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxProratedGroupI_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $100.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $33.34
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
  assertion result.tax_payable = $0.33
```

## Límite acumulado del grupo II y plazo propio del grupo I

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxCurrentBelow_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxCurrentBelow_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $499,999.99
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxCurrentEqual_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxCurrentEqual_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxCurrentAbove_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxCurrentAbove_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $500,000.01
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxHistoryBelow_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxHistoryBelow_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $100,000.00
  definition result.prior_gift_values equals $399,999.99
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxHistoryEqual_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxHistoryEqual_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $100,000.00
  definition result.prior_gift_values equals $400,000.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxHistoryAbove_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxHistoryAbove_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $100,000.00
  definition result.prior_gift_values equals $400,000.01
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxGroupIILate_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxGroupIILate_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxGroupIUncapped_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxGroupIUncapped_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxable_base equals $500,000.01
  definition result.prior_gift_values equals $300,000.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxGroupILate_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxGroupILate_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals false
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxGroupIV_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxGroupIV_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.taxable_base equals $500,000.00
  definition result.prior_gift_values equals $0.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals false
  definition result.succession_agreement_base equals $0.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxAgreementEligible_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxAgreementEligible_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $500,000.01
  definition result.prior_gift_values equals $100,000.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals true
  definition result.succession_agreement_base equals $400,000.00
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdDonationTaxAgreementOverLimit_Oracle:
  result scope Isd_aragon_donation_tax.AragonIsdDonationTax

scope Test_AragonIsdDonationTaxAgreementOverLimit_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.taxable_base equals $10,000.00
  definition result.prior_gift_values equals $100,000.00
  definition result.timely_filing equals true
  definition result.donation_benefits equals true
  definition result.succession_agreement_base equals $400,000.01
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```
