> Using Isd_castilla_y_leon_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-CL-09 · Pruebas del Coder · ISD 2026 · Castilla y León · Donaciones · bonificación y procedencia

```catala
#[test]
declaration scope Test_W8CL09_Coder_Accumulated:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_Accumulated:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $200.00
  assertion result.theoretical_taxable_base = $300.00

#[test]
declaration scope Test_W8CL09_Coder_CurrentOnly:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_CurrentOnly:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $100.00

#[test]
declaration scope Test_W8CL09_Coder_ZeroBase:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_ZeroBase:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00

#[test]
declaration scope Test_W8CL09_Coder_CentBase:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_CentBase:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01

#[test]
declaration scope Test_W8CL09_Coder_HistoryBefore:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_HistoryBefore:
  definition result.reduced_taxable_base equals $100
  # El expediente filtra el historial antes de entregar el agregado (art. 30 LISD).
  definition result.accumulated_previous_taxable_bases equals
    if (Date.add_round_down of |2023-05-14|, 3 year) >= |2026-05-15|
    then $200 else $0
  assertion result.theoretical_taxable_base = $100

#[test]
declaration scope Test_W8CL09_Coder_HistoryAnniversary:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_HistoryAnniversary:
  definition result.reduced_taxable_base equals $100
  # El expediente filtra el historial antes de entregar el agregado (art. 30 LISD).
  definition result.accumulated_previous_taxable_bases equals
    if (Date.add_round_down of |2023-05-15|, 3 year) >= |2026-05-15|
    then $200 else $0
  assertion result.theoretical_taxable_base = $300

#[test]
declaration scope Test_W8CL09_Coder_HistoryAfter:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Test_W8CL09_Coder_HistoryAfter:
  definition result.reduced_taxable_base equals $100
  # El expediente filtra el historial antes de entregar el agregado (art. 30 LISD).
  definition result.accumulated_previous_taxable_bases equals
    if (Date.add_round_down of |2023-05-16|, 3 year) >= |2026-05-15|
    then $200 else $0
  assertion result.theoretical_taxable_base = $300

#[test]
declaration scope Test_W8CL09_Coder_Standard:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Standard:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8CL09_Coder_Minor:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Minor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8CL09_Coder_Distant:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Distant:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8CL09_Coder_NoBase:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_NoBase:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8CL09_Coder_PriorOnly:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_PriorOnly:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $0.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8CL09_Coder_Excess:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Excess:
  definition result.reduced_taxable_base equals $500.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $5.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $50.00
  assertion result.regional_bonus_amount = $49.50
  assertion result.net_tax = $0.50

#[test]
declaration scope Test_W8CL09_Coder_StateFirst:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_StateFirst:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $90.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8CL09_Coder_Exhausted:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Exhausted:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $101.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8CL09_Coder_Precision:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Precision:
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $5.53
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $5.81
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $1.94
  assertion result.regional_bonus_amount = $1.92
  assertion result.net_tax = $0.02

#[test]
declaration scope Test_W8CL09_Coder_Missing_public_document:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Missing_public_document:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8CL09_Coder_Missing_source_of_funds_proven:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Missing_source_of_funds_proven:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals true
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8CL09_Coder_Missing_source_of_funds_declared:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_Missing_source_of_funds_declared:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8CL09_Coder_InKind:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_InKind:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  assertion result.tax_liability = $100.00
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8CL09_Coder_StateChain:
  accumulation scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation
  tariff scope Isd_state_tariff_and_tax.IsdStateTariff
  coefficient scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Test_W8CL09_Coder_StateChain:
  definition accumulation.reduced_taxable_base equals $1,000
  definition accumulation.accumulated_previous_taxable_bases equals $1,000
  definition tariff.taxable_base equals accumulation.theoretical_taxable_base
  definition tariff.regional_scale_approved equals false
  definition tariff.regional_regulation_applicable equals true
  definition tariff.real_obligation_to_contribute equals false
  definition tariff.real_estate_located_abroad equals false
  definition tariff.taxpayer_or_donor_not_resident equals false
  definition coefficient.relationship_group equals GroupII
  definition coefficient.preexisting_wealth equals $0
  definition coefficient.regional_coefficients_approved equals false
  definition coefficient.regional_regulation_applicable equals true
  definition coefficient.gross_tax equals tariff.gross_tax
  definition result.reduced_taxable_base equals $1,000
  definition result.theoretical_taxable_base equals accumulation.theoretical_taxable_base
  definition result.gross_tax equals tariff.gross_tax
  definition result.multiplier_coefficient equals coefficient.multiplier_coefficient
  definition result.excess_reduction equals coefficient.excess_reduction
  definition result.state_tax_liability equals coefficient.tax_liability
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  assertion accumulation.theoretical_taxable_base = $2,000
  assertion tariff.gross_tax = $153.00
  assertion coefficient.multiplier_coefficient = 1.0
  assertion coefficient.excess_reduction = $0
  assertion coefficient.tax_liability = $153.00
  assertion result.tax_liability = $76.50
  assertion result.regional_bonus_amount = $75.74
  assertion result.net_tax = $0.77
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8CL09_Coder_NegativePrior:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationAccumulation

scope Reject_W8CL09_Coder_NegativePrior:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals -$0.01

declaration scope Reject_W8CL09_Coder_InconsistentTax:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Reject_W8CL09_Coder_InconsistentTax:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $99.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true

declaration scope Reject_W8CL09_Coder_InconsistentBase:
  output result scope Isd_castilla_y_leon_donation_bonus.IsdCastillaYLeonDonationSettlement

scope Reject_W8CL09_Coder_InconsistentBase:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.public_document equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
```
