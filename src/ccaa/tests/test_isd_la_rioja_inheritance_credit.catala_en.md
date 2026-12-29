> Using Isd_la_rioja_inheritance_credit
> Using Isd_state_tariff_and_tax

# W8-LR-04 · Pruebas del Coder · ISD 2026 · La Rioja · Sucesiones · fundaciones y convivientes

```catala
#[test]
declaration scope Test_W8LR04_Coder_Accumulated:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_Accumulated:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $200.00
  assertion result.theoretical_taxable_base = $300.00

#[test]
declaration scope Test_W8LR04_Coder_CurrentOnly:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_CurrentOnly:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $100.00

#[test]
declaration scope Test_W8LR04_Coder_ZeroBase:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_ZeroBase:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00

#[test]
declaration scope Test_W8LR04_Coder_CentBase:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_CentBase:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01

#[test]
declaration scope Test_W8LR04_Coder_HistoryBefore:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_HistoryBefore:
  definition result.reduced_taxable_base equals $100
  # El expediente filtra el historial antes de entregar el agregado (art. 30 LISD).
  definition result.accumulated_previous_taxable_bases equals
    if (Date.add_round_down of |2022-05-14|, 4 year) >= |2026-05-15|
    then $200 else $0
  assertion result.theoretical_taxable_base = $100

#[test]
declaration scope Test_W8LR04_Coder_HistoryAnniversary:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_HistoryAnniversary:
  definition result.reduced_taxable_base equals $100
  # El expediente filtra el historial antes de entregar el agregado (art. 30 LISD).
  definition result.accumulated_previous_taxable_bases equals
    if (Date.add_round_down of |2022-05-15|, 4 year) >= |2026-05-15|
    then $200 else $0
  assertion result.theoretical_taxable_base = $300

#[test]
declaration scope Test_W8LR04_Coder_HistoryAfter:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Test_W8LR04_Coder_HistoryAfter:
  definition result.reduced_taxable_base equals $100
  # El expediente filtra el historial antes de entregar el agregado (art. 30 LISD).
  definition result.accumulated_previous_taxable_bases equals
    if (Date.add_round_down of |2022-05-16|, 4 year) >= |2026-05-15|
    then $200 else $0
  assertion result.theoretical_taxable_base = $300

#[test]
declaration scope Test_W8LR04_Coder_Standard:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Standard:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Minor:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Minor:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Distant:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Distant:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8LR04_Coder_NoBase:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_NoBase:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $0.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8LR04_Coder_PriorOnly:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_PriorOnly:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $0.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8LR04_Coder_Excess:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Excess:
  definition result.reduced_taxable_base equals $500.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $5.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $50.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $49.50
  assertion result.net_tax = $0.50

#[test]
declaration scope Test_W8LR04_Coder_StateFirst:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_StateFirst:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $89.10
  assertion result.net_tax = $0.90

#[test]
declaration scope Test_W8LR04_Coder_Exhausted:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Exhausted:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $101.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8LR04_Coder_Precision:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Precision:
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $5.53
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $5.81
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $1.94
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $1.92
  assertion result.net_tax = $0.02

#[test]
declaration scope Test_W8LR04_Coder_Care15Years0:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care15Years0:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8LR04_Coder_Care15Years14:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care15Years14:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 14
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8LR04_Coder_Care15Years15:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care15Years15:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Care15Years16:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care15Years16:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 16
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Care10Years0:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care10Years0:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8LR04_Coder_Care10Years9:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care10Years9:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 9
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8LR04_Coder_Care10Years10:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care10Years10:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Care10Years11:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Care10Years11:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 11
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Overlap:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Overlap:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_FoundationDate0:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_FoundationDate0:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_FoundationDate1:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_FoundationDate1:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2026-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_FoundationDate2:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_FoundationDate2:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $25.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $74.25
  assertion result.net_tax = $0.75

#[test]
declaration scope Test_W8LR04_Coder_FoundationDate3:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_FoundationDate3:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $25.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $74.25
  assertion result.net_tax = $0.75

#[test]
declaration scope Test_W8LR04_Coder_FoundationDate4:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_FoundationDate4:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2028-01-01|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_Committed:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Committed:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals true
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $25.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $74.25
  assertion result.net_tax = $0.75

#[test]
declaration scope Test_W8LR04_Coder_LateDespiteCommitment:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_LateDespiteCommitment:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2028-01-01|
  definition result.contribution_committed_within_year equals true
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_NoChoice:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_NoChoice:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_NoRegistration:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_NoRegistration:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8LR04_Coder_GroupIV:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_GroupIV:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $25.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $75.00

#[test]
declaration scope Test_W8LR04_Coder_Unused:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Unused:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $500.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $90.00
  assertion result.unused_foundation_credit = $35.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8LR04_Coder_Combined:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_Combined:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $100.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $100.00
  assertion result.foundation_deduction = $25.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $64.35
  assertion result.net_tax = $0.65

#[test]
declaration scope Test_W8LR04_Coder_FractionalCredit:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_FractionalCredit:
  definition result.reduced_taxable_base equals $10.00
  definition result.theoretical_taxable_base equals $30.00
  definition result.gross_tax equals $5.53
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $5.81
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.01
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $1.94
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $1.91
  assertion result.net_tax = $0.02

#[test]
declaration scope Test_W8LR04_Coder_StateChain:
  accumulation scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
  tariff scope Isd_state_tariff_and_tax.IsdStateTariff
  coefficient scope Isd_state_tariff_and_tax.IsdMultiplierCoefficient
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Test_W8LR04_Coder_StateChain:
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
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion accumulation.theoretical_taxable_base = $2,000
  assertion tariff.gross_tax = $153.00
  assertion coefficient.multiplier_coefficient = 1.0
  assertion coefficient.excess_reduction = $0
  assertion coefficient.tax_liability = $153.00
  assertion result.tax_liability = $76.50
  assertion result.relationship_deduction = $75.74
  assertion result.net_tax = $0.77
```

## Entradas que deben fallar por aserción · ADR 083 §2

Ejecutar cada ámbito `Reject_` por separado con `catala interpret --whole-program -s`.

```catala
declaration scope Reject_W8LR04_Coder_NegativePrior:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation

scope Reject_W8LR04_Coder_NegativePrior:
  definition result.reduced_taxable_base equals $100.00
  definition result.accumulated_previous_taxable_bases equals -$0.01

declaration scope Reject_W8LR04_Coder_InconsistentTax:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Reject_W8LR04_Coder_InconsistentTax:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $1,000.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $99.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true

declaration scope Reject_W8LR04_Coder_InconsistentBase:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement

scope Reject_W8LR04_Coder_InconsistentBase:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $100.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $100.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-12-31|
  definition result.contribution_date equals Present content |2027-12-31|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
```
