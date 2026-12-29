> Using Isd_aragon_inheritance_tax
> Using Isd_state_tariff_and_tax

# W8-AR-13 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceTax_AmountZero:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_AmountZero:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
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

#[test]
declaration scope Test_AragonIsdInheritanceTax_AmountBelow:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_AmountBelow:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals -$0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals -$0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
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

#[test]
declaration scope Test_AragonIsdInheritanceTax_AmountAt:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_AmountAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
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

#[test]
declaration scope Test_AragonIsdInheritanceTax_AmountAbove:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_AmountAbove:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $0.01
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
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

#[test]
declaration scope Test_AragonIsdInheritanceTax_NoTheory:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_NoTheory:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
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

#[test]
declaration scope Test_AragonIsdInheritanceTax_NoCurrent:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_NoCurrent:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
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

#[test]
declaration scope Test_AragonIsdInheritanceTax_Correction:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Correction:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $2,000.00
  definition result.gross_tax equals $80.00
  definition result.multiplier_coefficient equals 1.2
  definition result.theoretical_liability equals $90.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $45.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $45.00
  assertion result.tax_payable = $45.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Prepayments:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Prepayments:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $15.00
  definition result.state_deductions equals $20.00
  definition result.payments_on_account equals $75.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $65.00
  assertion result.tax_payable = -$10.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Floor:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Floor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $150.00
  definition result.payments_on_account equals $1.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = -$1.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_GroupI:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_GroupI:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00
  assertion result.tax_payable = $1.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Remaining:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Remaining:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $20.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $80.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Fractions:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Fractions:
  definition result.reduced_taxable_base equals $2.00
  definition result.theoretical_taxable_base equals $3.00
  definition result.gross_tax equals $1.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $1.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $0.67
  assertion result.regional_bonus_amount = $0.66
  assertion result.net_tax = $0.01
  assertion result.tax_payable = $0.01

#[test]
declaration scope Test_AragonIsdInheritanceTax_HomeZero:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_HomeZero:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $0.00
  definition result.net_home_in_reduced_base equals $0.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_HomeBelow:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_HomeBelow:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $299,999.99
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $26.00
  assertion result.net_tax = $74.00
  assertion result.tax_payable = $74.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_HomeAt:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_HomeAt:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $300,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $26.00
  assertion result.net_tax = $74.00
  assertion result.tax_payable = $74.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_HomeAbove:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_HomeAbove:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $300,000.01
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_HomeZeroBase:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_HomeZeroBase:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_HomeFull:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_HomeFull:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $1,000.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $65.00
  assertion result.net_tax = $35.00
  assertion result.tax_payable = $35.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_NoElection:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_NoElection:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_NoKinship:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_NoKinship:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals false
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Both:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Both:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupI
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $100.00
  assertion result.net_tax = $0.00
  assertion result.tax_payable = $0.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Fiduciary:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Fiduciary:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $10.00
  definition result.state_deductions equals $10.00
  definition result.payments_on_account equals $40.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $20.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $26.00
  assertion result.net_tax = $34.00
  assertion result.tax_payable = -$6.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Retention0:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Retention0:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Retention4:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Retention4:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals false
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
  assertion result.tax_payable = $100.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Retention5:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Retention5:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $26.00
  assertion result.net_tax = $74.00
  assertion result.tax_payable = $74.00

#[test]
declaration scope Test_AragonIsdInheritanceTax_Retention6:
  output result scope Isd_aragon_inheritance_tax.AragonIsdInheritanceTax

scope Test_AragonIsdInheritanceTax_Retention6:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.theoretical_liability equals $100.00
  definition result.state_bonuses equals $0.00
  definition result.state_deductions equals $0.00
  definition result.payments_on_account equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.home_value equals $200,000.00
  definition result.net_home_in_reduced_base equals $400.00
  definition result.eligible_home_relative equals true
  definition result.home_retained_or_death equals true
  definition result.fiduciary_credit equals $0.00
  definition result.housing_bonus_elected equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $26.00
  assertion result.net_tax = $74.00
  assertion result.tax_payable = $74.00
```
