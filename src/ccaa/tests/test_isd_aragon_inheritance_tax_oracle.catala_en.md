> Using Isd_aragon_inheritance_tax
> Using Isd_state_tariff_and_tax

# W8-AR-13 · ISD 2026 · Aragón · Sucesiones · cuota estatal y bonificaciones · Oracle

El 65 % recae sobre la cuota atribuible al valor neto incorporado, con límite de 300.000 € sobre la vivienda completa y permanencia de cinco años ya acreditada. El grupo I recibe el 99 % y el crédito fiduciario se descuenta una sola vez.

## Cuota teórica, prorrata y saldo firmado

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNoBenefits_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNoBenefits_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxProrated_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxProrated_Oracle:
  definition result.reduced_taxable_base equals $2,500.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $250.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $250.00
  assertion result.tax_payable = $250.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxCoefficient_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxCoefficient_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.25
  definition result.theoretical_liability equals $1,250.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,250.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,250.00
  assertion result.tax_payable = $1,250.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxStateRelief_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxStateRelief_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $200.00
  definition result.state_deductions equals $100.00
  definition result.payments_on_account equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $600.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxFloor_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxFloor_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $1,100.00
  definition result.payments_on_account equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$100.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxOverpayment_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxOverpayment_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $1,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = -$0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxZeroDivisor_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxZeroCurrent_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxZeroCurrent_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNoTheoreticalBase_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNoTheoreticalBase_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxStateBonusExhausted_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxStateBonusExhausted_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $1,000.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNegativeDivisor_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNegativeDivisor_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals -$0.01
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxCent_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxCent_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $0.01
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxGroupI_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxGroupI_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $990.00
  assertion result.net_tax = $10.00
  assertion result.tax_payable = $10.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxGroupIRounding_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxGroupIRounding_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $100.49
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.49
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $100.49
  assertion result.regional_bonus_amount = $99.49
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxProratedGroupI_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxProratedGroupI_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $3,000.00
  definition result.gross_tax equals $100.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $33.34
  assertion result.regional_bonus_amount = $33.00
  assertion result.net_tax = $0.33
  assertion result.tax_payable = $0.33
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxFiduciaryCredit_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxFiduciaryCredit_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $100.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $200.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $800.00
  assertion result.tax_payable = $700.00
```

## Vivienda de 300.000 € con 4.000 € netos de 10.000 € de base

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxHomeBelow_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxHomeBelow_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $299,999.99
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $260.00
  assertion result.net_tax = $740.00
  assertion result.tax_payable = $740.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxHomeEqual_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxHomeEqual_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $260.00
  assertion result.net_tax = $740.00
  assertion result.tax_payable = $740.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxHomeAbove_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxHomeAbove_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.01
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNoHome_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNoHome_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNoNetValue_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNoNetValue_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxEntireBase_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxEntireBase_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $10,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $650.00
  assertion result.net_tax = $350.00
  assertion result.tax_payable = $350.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxHomeZeroDivisor_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxHomeZeroDivisor_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNoElection_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNoElection_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNoRelationship_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNoRelationship_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxNotRetained_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxNotRetained_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $1,000.00
  assertion result.tax_payable = $1,000.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxProratedHome_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxProratedHome_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $20,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $500.00
  assertion result.regional_bonus_amount = $130.00
  assertion result.net_tax = $370.00
  assertion result.tax_payable = $370.00
```

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTaxHomeWithCredit_Oracle:
  result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTaxHomeWithCredit_Oracle:
  definition result.reduced_taxable_base equals $10,000.00
  definition result.theoretical_taxable_base equals $10,000.00
  definition result.gross_tax equals $1,000.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1,000.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $20.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $4,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $40.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $1,000.00
  assertion result.regional_bonus_amount = $260.00
  assertion result.net_tax = $700.00
  assertion result.tax_payable = $680.00
```
