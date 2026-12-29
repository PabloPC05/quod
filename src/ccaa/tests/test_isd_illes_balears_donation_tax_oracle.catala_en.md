> Using Isd_illes_balears_donation_tax
> Using Isd_state_tariff_and_tax

# W8-IB-27 · ISD 2026 · Illes Balears · Donaciones · líquida, deducción e ingreso

Arts. 53 ter a 55. La deducción se calcula sobre 900 € tras descontar 100 € estatales. En III se deducen 540 € o 315 €. Si falla la escritura inmobiliaria, I y II pueden deducir 900 € menos el 7 % de 10.000 €.

La calificación de los colaterales de segundo o tercer grado es una entrada. En las entregas financieras se exigen tanto la justificación del origen como su constancia en escritura.

```catala
#[test]
declaration scope Test_IB27_Negative_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_Negative_Oracle:
  definition result.tax_after_bonuses equals -$0.01
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $0.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_IB27_Zero_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_Zero_Oracle:
  definition result.tax_after_bonuses equals $0.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $0.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_IB27_Cent_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_Cent_Oracle:
  definition result.tax_after_bonuses equals $0.01
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $0.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.01
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_IB27_GroupI_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_GroupI_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $900.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$50.00
```

```catala
#[test]
declaration scope Test_IB27_GroupII_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_GroupII_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $900.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$50.00
```

```catala
#[test]
declaration scope Test_IB27_SecondDegree_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_SecondDegree_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $540.00
  assertion result.net_tax = $360.00
  assertion result.tax_payable = $310.00
```

```catala
#[test]
declaration scope Test_IB27_ThirdDegree_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_ThirdDegree_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $600.00
  assertion result.net_tax = $400.00
  assertion result.tax_payable = $350.00
```

```catala
#[test]
declaration scope Test_IB27_Affinity_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_Affinity_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $315.00
  assertion result.net_tax = $585.00
  assertion result.tax_payable = $535.00
```

```catala
#[test]
declaration scope Test_IB27_FourthDegree_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_FourthDegree_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_Unclaimed_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_Unclaimed_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals false
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_StateExhausted_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_StateExhausted_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $1,100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$50.00
```

```catala
#[test]
declaration scope Test_IB27_NonCompliantIII_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_NonCompliantIII_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_OtherPropertyIII_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_OtherPropertyIII_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals false
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_FinancialGift_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_FinancialGift_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals true
  definition result.origin_proven equals true
  definition result.origin_in_deed equals true
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $540.00
  assertion result.net_tax = $360.00
  assertion result.tax_payable = $310.00
```

```catala
#[test]
declaration scope Test_IB27_NoProof_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_NoProof_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals true
  definition result.origin_proven equals false
  definition result.origin_in_deed equals true
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_NoDeed_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_NoDeed_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.blood_collateral_second_or_third equals true
  definition result.property_compliant equals true
  definition result.financial_gift equals true
  definition result.origin_proven equals true
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_AlternativeI_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_AlternativeI_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $200.00
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $650.00
```

```catala
#[test]
declaration scope Test_IB27_OtherPropertyII_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_OtherPropertyII_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals true
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals false
  assertion result.regional_deduction = $200.00
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $650.00
```

```catala
#[test]
declaration scope Test_IB27_AlternativeNoProof_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_AlternativeNoProof_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals true
  definition result.origin_proven equals false
  definition result.origin_in_deed equals true
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_AlternativeNoDeed_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_AlternativeNoDeed_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals true
  definition result.origin_proven equals true
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_AlternativeNotClaimed_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_AlternativeNotClaimed_Oracle:
  definition result.tax_after_bonuses equals $1,000.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals false
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $900.00
  assertion result.tax_payable = $850.00
```

```catala
#[test]
declaration scope Test_IB27_SevenPercentBelow_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_SevenPercentBelow_Oracle:
  definition result.tax_after_bonuses equals $799.99
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $699.99
  assertion result.tax_payable = $649.99
```

```catala
#[test]
declaration scope Test_IB27_SevenPercentAt_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_SevenPercentAt_Oracle:
  definition result.tax_after_bonuses equals $800.00
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.00
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $650.00
```

```catala
#[test]
declaration scope Test_IB27_SevenPercentAbove_Oracle:
  output result scope Isd_illes_balears_donation_tax.BalearicIslandsIsdDonationTax

scope Test_IB27_SevenPercentAbove_Oracle:
  definition result.tax_after_bonuses equals $800.01
  definition result.reduced_taxable_base equals $10,000.00
  definition result.state_deductions equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.blood_collateral_second_or_third equals false
  definition result.property_compliant equals false
  definition result.financial_gift equals false
  definition result.origin_proven equals false
  definition result.origin_in_deed equals false
  definition result.deduction_claimed equals true
  definition result.payments_on_account equals $50.00
  definition result.all_other_properties_compliant equals true
  assertion result.regional_deduction = $0.01
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $650.00
```
