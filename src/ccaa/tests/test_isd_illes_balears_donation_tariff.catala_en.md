> Using Isd_illes_balears_donation_tariff
> Using Isd_state_tariff_and_tax

# W8-IB-25 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB25_Scale0Zero:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale0Zero:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8IB25_Scale0Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale0Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8IB25_Scale0At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8IB25_Scale0Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8IB25_Scale8000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale8000Below:
  definition result.reduced_taxable_base equals $7,999.99
  definition result.theoretical_taxable_base equals $7,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_Scale8000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale8000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_Scale8000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale8000Above:
  definition result.reduced_taxable_base equals $8,000.01
  definition result.theoretical_taxable_base equals $8,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_Scale16000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale16000Below:
  definition result.reduced_taxable_base equals $15,999.99
  definition result.theoretical_taxable_base equals $15,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,292.00

#[test]
declaration scope Test_W8IB25_Scale16000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale16000At:
  definition result.reduced_taxable_base equals $16,000.00
  definition result.theoretical_taxable_base equals $16,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,292.00

#[test]
declaration scope Test_W8IB25_Scale16000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale16000Above:
  definition result.reduced_taxable_base equals $16,000.01
  definition result.theoretical_taxable_base equals $16,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,292.00

#[test]
declaration scope Test_W8IB25_Scale24000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale24000Below:
  definition result.reduced_taxable_base equals $23,999.99
  definition result.theoretical_taxable_base equals $23,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,040.00

#[test]
declaration scope Test_W8IB25_Scale24000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale24000At:
  definition result.reduced_taxable_base equals $24,000.00
  definition result.theoretical_taxable_base equals $24,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,040.00

#[test]
declaration scope Test_W8IB25_Scale24000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale24000Above:
  definition result.reduced_taxable_base equals $24,000.01
  definition result.theoretical_taxable_base equals $24,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,040.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,040.00

#[test]
declaration scope Test_W8IB25_Scale32000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale32000Below:
  definition result.reduced_taxable_base equals $31,999.99
  definition result.theoretical_taxable_base equals $31,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,856.00

#[test]
declaration scope Test_W8IB25_Scale32000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale32000At:
  definition result.reduced_taxable_base equals $32,000.00
  definition result.theoretical_taxable_base equals $32,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,856.00

#[test]
declaration scope Test_W8IB25_Scale32000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale32000Above:
  definition result.reduced_taxable_base equals $32,000.01
  definition result.theoretical_taxable_base equals $32,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $2,856.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $2,856.00

#[test]
declaration scope Test_W8IB25_Scale40000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale40000Below:
  definition result.reduced_taxable_base equals $39,999.99
  definition result.theoretical_taxable_base equals $39,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,740.00

#[test]
declaration scope Test_W8IB25_Scale40000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale40000At:
  definition result.reduced_taxable_base equals $40,000.00
  definition result.theoretical_taxable_base equals $40,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,740.00

#[test]
declaration scope Test_W8IB25_Scale40000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale40000Above:
  definition result.reduced_taxable_base equals $40,000.01
  definition result.theoretical_taxable_base equals $40,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $3,740.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $3,740.00

#[test]
declaration scope Test_W8IB25_Scale48000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale48000Below:
  definition result.reduced_taxable_base equals $47,999.99
  definition result.theoretical_taxable_base equals $47,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,692.00

#[test]
declaration scope Test_W8IB25_Scale48000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale48000At:
  definition result.reduced_taxable_base equals $48,000.00
  definition result.theoretical_taxable_base equals $48,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,692.00

#[test]
declaration scope Test_W8IB25_Scale48000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale48000Above:
  definition result.reduced_taxable_base equals $48,000.01
  definition result.theoretical_taxable_base equals $48,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $4,692.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $4,692.00

#[test]
declaration scope Test_W8IB25_Scale56000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale56000Below:
  definition result.reduced_taxable_base equals $55,999.99
  definition result.theoretical_taxable_base equals $55,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $5,712.00

#[test]
declaration scope Test_W8IB25_Scale56000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale56000At:
  definition result.reduced_taxable_base equals $56,000.00
  definition result.theoretical_taxable_base equals $56,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $5,712.00

#[test]
declaration scope Test_W8IB25_Scale56000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale56000Above:
  definition result.reduced_taxable_base equals $56,000.01
  definition result.theoretical_taxable_base equals $56,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $5,712.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $5,712.00

#[test]
declaration scope Test_W8IB25_Scale64000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale64000Below:
  definition result.reduced_taxable_base equals $63,999.99
  definition result.theoretical_taxable_base equals $63,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00

#[test]
declaration scope Test_W8IB25_Scale64000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale64000At:
  definition result.reduced_taxable_base equals $64,000.00
  definition result.theoretical_taxable_base equals $64,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00

#[test]
declaration scope Test_W8IB25_Scale64000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale64000Above:
  definition result.reduced_taxable_base equals $64,000.01
  definition result.theoretical_taxable_base equals $64,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $6,800.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $6,800.00

#[test]
declaration scope Test_W8IB25_Scale72000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale72000Below:
  definition result.reduced_taxable_base equals $71,999.99
  definition result.theoretical_taxable_base equals $71,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,956.00

#[test]
declaration scope Test_W8IB25_Scale72000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale72000At:
  definition result.reduced_taxable_base equals $72,000.00
  definition result.theoretical_taxable_base equals $72,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,956.00

#[test]
declaration scope Test_W8IB25_Scale72000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale72000Above:
  definition result.reduced_taxable_base equals $72,000.01
  definition result.theoretical_taxable_base equals $72,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $7,956.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $7,956.00

#[test]
declaration scope Test_W8IB25_Scale80000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale80000Below:
  definition result.reduced_taxable_base equals $79,999.99
  definition result.theoretical_taxable_base equals $79,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,180.00

#[test]
declaration scope Test_W8IB25_Scale80000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale80000At:
  definition result.reduced_taxable_base equals $80,000.00
  definition result.theoretical_taxable_base equals $80,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,180.00

#[test]
declaration scope Test_W8IB25_Scale80000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale80000Above:
  definition result.reduced_taxable_base equals $80,000.01
  definition result.theoretical_taxable_base equals $80,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $9,180.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $9,180.00

#[test]
declaration scope Test_W8IB25_Scale120000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale120000Below:
  definition result.reduced_taxable_base equals $119,999.99
  definition result.theoretical_taxable_base equals $119,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00

#[test]
declaration scope Test_W8IB25_Scale120000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale120000At:
  definition result.reduced_taxable_base equals $120,000.00
  definition result.theoretical_taxable_base equals $120,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00

#[test]
declaration scope Test_W8IB25_Scale120000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale120000Above:
  definition result.reduced_taxable_base equals $120,000.01
  definition result.theoretical_taxable_base equals $120,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $15,640.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $15,640.00

#[test]
declaration scope Test_W8IB25_Scale160000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale160000Below:
  definition result.reduced_taxable_base equals $159,999.99
  definition result.theoretical_taxable_base equals $159,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $23,120.00

#[test]
declaration scope Test_W8IB25_Scale160000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale160000At:
  definition result.reduced_taxable_base equals $160,000.00
  definition result.theoretical_taxable_base equals $160,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $23,120.00

#[test]
declaration scope Test_W8IB25_Scale160000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale160000Above:
  definition result.reduced_taxable_base equals $160,000.01
  definition result.theoretical_taxable_base equals $160,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $23,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $23,120.00

#[test]
declaration scope Test_W8IB25_Scale240000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale240000Below:
  definition result.reduced_taxable_base equals $239,999.99
  definition result.theoretical_taxable_base equals $239,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $40,120.00

#[test]
declaration scope Test_W8IB25_Scale240000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale240000At:
  definition result.reduced_taxable_base equals $240,000.00
  definition result.theoretical_taxable_base equals $240,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $40,120.00

#[test]
declaration scope Test_W8IB25_Scale240000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale240000Above:
  definition result.reduced_taxable_base equals $240,000.01
  definition result.theoretical_taxable_base equals $240,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $40,120.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $40,120.00

#[test]
declaration scope Test_W8IB25_Scale400000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale400000Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $80,920.00

#[test]
declaration scope Test_W8IB25_Scale400000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale400000At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $80,920.00

#[test]
declaration scope Test_W8IB25_Scale400000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale400000Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $80,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $80,920.00

#[test]
declaration scope Test_W8IB25_Scale800000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale800000Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $199,920.00

#[test]
declaration scope Test_W8IB25_Scale800000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale800000At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $199,920.00

#[test]
declaration scope Test_W8IB25_Scale800000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Scale800000Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $199,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $199,920.00

#[test]
declaration scope Test_W8IB25_Direct400000Zero:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct400000Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_Direct400000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct400000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_Direct400000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct400000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_Direct400000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct400000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $30.59
  assertion result.tax_liability = $612.01

#[test]
declaration scope Test_W8IB25_Direct2000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct2000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $642.60

#[test]
declaration scope Test_W8IB25_Direct2000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct2000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $642.60

#[test]
declaration scope Test_W8IB25_Direct2000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct2000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.excess_reduction = $30.59
  assertion result.tax_liability = $642.61

#[test]
declaration scope Test_W8IB25_Direct4000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct4000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $673.20

#[test]
declaration scope Test_W8IB25_Direct4000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct4000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $673.20

#[test]
declaration scope Test_W8IB25_Direct4000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Direct4000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.excess_reduction = $61.19
  assertion result.tax_liability = $673.21

#[test]
declaration scope Test_W8IB25_Blood400000Zero:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood400000Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $971.98

#[test]
declaration scope Test_W8IB25_Blood400000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood400000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $971.98

#[test]
declaration scope Test_W8IB25_Blood400000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood400000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $971.98

#[test]
declaration scope Test_W8IB25_Blood400000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood400000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.excess_reduction = $48.58
  assertion result.tax_liability = $971.99

#[test]
declaration scope Test_W8IB25_Blood2000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood2000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,020.57

#[test]
declaration scope Test_W8IB25_Blood2000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood2000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.6676
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,020.57

#[test]
declaration scope Test_W8IB25_Blood2000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood2000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.excess_reduction = $48.64
  assertion result.tax_liability = $1,020.58

#[test]
declaration scope Test_W8IB25_Blood4000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood4000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,069.23

#[test]
declaration scope Test_W8IB25_Blood4000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood4000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.7471
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,069.23

#[test]
declaration scope Test_W8IB25_Blood4000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Blood4000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.9059
  assertion result.excess_reduction = $97.18
  assertion result.tax_liability = $1,069.24

#[test]
declaration scope Test_W8IB25_Affinity400000Zero:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity400000Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.95
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,193.40

#[test]
declaration scope Test_W8IB25_Affinity400000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity400000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.95
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,193.40

#[test]
declaration scope Test_W8IB25_Affinity400000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity400000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.95
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,193.40

#[test]
declaration scope Test_W8IB25_Affinity400000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity400000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $30.59
  assertion result.tax_liability = $1,193.41

#[test]
declaration scope Test_W8IB25_Affinity2000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity2000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,224.00

#[test]
declaration scope Test_W8IB25_Affinity2000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity2000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,224.00

#[test]
declaration scope Test_W8IB25_Affinity2000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity2000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.excess_reduction = $61.19
  assertion result.tax_liability = $1,224.01

#[test]
declaration scope Test_W8IB25_Affinity4000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity4000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,285.20

#[test]
declaration scope Test_W8IB25_Affinity4000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity4000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,285.20

#[test]
declaration scope Test_W8IB25_Affinity4000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Affinity4000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals true
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.3
  assertion result.excess_reduction = $122.39
  assertion result.tax_liability = $1,285.21

#[test]
declaration scope Test_W8IB25_Other400000Zero:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other400000Zero:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,224.00

#[test]
declaration scope Test_W8IB25_Other400000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other400000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $399,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,224.00

#[test]
declaration scope Test_W8IB25_Other400000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other400000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,224.00

#[test]
declaration scope Test_W8IB25_Other400000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other400000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.excess_reduction = $61.19
  assertion result.tax_liability = $1,224.01

#[test]
declaration scope Test_W8IB25_Other2000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other2000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,285.20

#[test]
declaration scope Test_W8IB25_Other2000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other2000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.1
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,285.20

#[test]
declaration scope Test_W8IB25_Other2000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other2000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.excess_reduction = $61.19
  assertion result.tax_liability = $1,285.21

#[test]
declaration scope Test_W8IB25_Other4000000Below:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other4000000Below:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,346.40

#[test]
declaration scope Test_W8IB25_Other4000000At:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other4000000At:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.2
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $1,346.40

#[test]
declaration scope Test_W8IB25_Other4000000Above:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_Other4000000Above:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 2.4
  assertion result.excess_reduction = $122.39
  assertion result.tax_liability = $1,346.41

#[test]
declaration scope Test_W8IB25_GiftsExcluded:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_GiftsExcluded:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $450,000.00
  definition result.prior_taxed_gifts equals $50,000.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $612.00

#[test]
declaration scope Test_W8IB25_NoJumpBeyondDifference:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_NoJumpBeyondDifference:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $400,030.61
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $642.60

#[test]
declaration scope Test_W8IB25_JumpEquality:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_JumpEquality:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $400,030.60
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $642.60

#[test]
declaration scope Test_W8IB25_JumpCent:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_JumpCent:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $400,030.59
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $0.01
  assertion result.tax_liability = $642.59

#[test]
declaration scope Test_W8IB25_PriorBases:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_PriorBases:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $16,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $646.00

#[test]
declaration scope Test_W8IB25_JumpBeforeAllocation:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_JumpBeforeAllocation:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $16,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $400,000.01
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $1,292.00
  assertion result.multiplier_coefficient = 1.05
  assertion result.excess_reduction = $64.59
  assertion result.tax_liability = $646.01

#[test]
declaration scope Test_W8IB25_ZeroDivisor:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_ZeroDivisor:
  definition result.reduced_taxable_base equals $8,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8IB25_ZeroCurrent:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_ZeroCurrent:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $8,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $612.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.00

#[test]
declaration scope Test_W8IB25_NoDoubleRounding:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_NoDoubleRounding:
  definition result.reduced_taxable_base equals $0.05
  definition result.theoretical_taxable_base equals $0.05
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $0.01

#[test]
declaration scope Test_W8IB25_LastMarginal:
  output result scope Isd_illes_balears_donation_tariff.BalearicIslandsIsdDonationTariff

scope Test_W8IB25_LastMarginal:
  definition result.reduced_taxable_base equals $900,000.00
  definition result.theoretical_taxable_base equals $900,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.prior_taxed_gifts equals $0.00
  definition result.collateral_by_affinity equals false
  assertion result.gross_tax = $233,920.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.excess_reduction = $0.00
  assertion result.tax_liability = $233,920.00
```
