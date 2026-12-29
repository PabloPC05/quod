> Using Isd_cataluna_donation_tariff
> Using Isd_state_tariff_and_tax
> Using Fiscal_math

# W8-CT-34 · ISD 2026 · Cataluña · Donaciones · tarifa y coeficiente · Oracle

Las cuotas de arranque se leen en la tabla. El céntimo contiguo no mueve la íntegra redondeada. La cuota teórica se imputa según la proporción de la adquisición actual (art. 30 LISD).

```catala

#[test]
declaration scope Test_W8CT34_zero_denominator_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_zero_denominator_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.applicable_scale = [
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $0.00
      -- bracket_width: Present content $50,000.00
      -- applicable_rate: 0.07
    };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $50,000.00
      -- bracket_width: Present content $100,000.00
      -- applicable_rate: 0.11
    };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $150,000.00
      -- bracket_width: Present content $250,000.00
      -- applicable_rate: 0.17
    };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $400,000.00
      -- bracket_width: Present content $400,000.00
      -- applicable_rate: 0.24
    };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $800,000.00
      -- bracket_width: Absent
      -- applicable_rate: 0.32
    }])
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8CT34_one_cent_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_one_cent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8CT34_negative_current_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_negative_current_Oracle:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8CT34_base_50000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_50000_below_Oracle:
  definition result.reduced_taxable_base equals $49,999.99
  definition result.theoretical_taxable_base equals $49,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_base_50000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_50000_at_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_base_50000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_50000_above_Oracle:
  definition result.reduced_taxable_base equals $50,000.01
  definition result.theoretical_taxable_base equals $50,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_base_150000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_150000_below_Oracle:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.theoretical_taxable_base equals $149,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $14,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $14,500.00)

#[test]
declaration scope Test_W8CT34_base_150000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_150000_at_Oracle:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $14,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $14,500.00)

#[test]
declaration scope Test_W8CT34_base_150000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_150000_above_Oracle:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.theoretical_taxable_base equals $150,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $14,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $14,500.00)

#[test]
declaration scope Test_W8CT34_base_400000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_400000_below_Oracle:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $57,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $57,000.00)

#[test]
declaration scope Test_W8CT34_base_400000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_400000_at_Oracle:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $57,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $57,000.00)

#[test]
declaration scope Test_W8CT34_base_400000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_400000_above_Oracle:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $57,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $57,000.00)

#[test]
declaration scope Test_W8CT34_base_800000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_800000_below_Oracle:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $153,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $153,000.00)

#[test]
declaration scope Test_W8CT34_base_800000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_800000_at_Oracle:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $153,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $153,000.00)

#[test]
declaration scope Test_W8CT34_base_800000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_800000_above_Oracle:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $153,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $153,000.00)

#[test]
declaration scope Test_W8CT34_last_band_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_last_band_Oracle:
  definition result.reduced_taxable_base equals $900,000.00
  definition result.theoretical_taxable_base equals $900,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $185,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $185,000.00)

#[test]
declaration scope Test_W8CT34_wealth_500000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_500000_below_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $499,999.99
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_wealth_500000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_500000_at_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_wealth_500000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_500000_above_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $500,000.01
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.1)
  assertion (result.tax_liability = $3,850.00)

#[test]
declaration scope Test_W8CT34_wealth_2000000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_2000000_below_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.1)
  assertion (result.tax_liability = $3,850.00)

#[test]
declaration scope Test_W8CT34_wealth_2000000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_2000000_at_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.1)
  assertion (result.tax_liability = $3,850.00)

#[test]
declaration scope Test_W8CT34_wealth_2000000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_2000000_above_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.15)
  assertion (result.tax_liability = $4,025.00)

#[test]
declaration scope Test_W8CT34_wealth_4000000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_4000000_below_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.15)
  assertion (result.tax_liability = $4,025.00)

#[test]
declaration scope Test_W8CT34_wealth_4000000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_4000000_at_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.15)
  assertion (result.tax_liability = $4,025.00)

#[test]
declaration scope Test_W8CT34_wealth_4000000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_wealth_4000000_above_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.2)
  assertion (result.tax_liability = $4,200.00)

#[test]
declaration scope Test_W8CT34_group_one_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_group_one_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.2)
  assertion (result.tax_liability = $4,200.00)

#[test]
declaration scope Test_W8CT34_group_three_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_group_three_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.5882)
  assertion (result.tax_liability = $5,558.70)

#[test]
declaration scope Test_W8CT34_group_four_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_group_four_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 2.0)
  assertion (result.tax_liability = $7,000.00)

#[test]
declaration scope Test_W8CT34_one_quarter_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_one_quarter_Oracle:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $600,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $57,000.00)
  assertion (result.multiplier_coefficient = 1.1)
  assertion (result.tax_liability = $15,675.00)

#[test]
declaration scope Test_W8CT34_base_200000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_200000_below_Oracle:
  definition result.reduced_taxable_base equals $199,999.99
  definition result.theoretical_taxable_base equals $199,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $10,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $10,000.00)

#[test]
declaration scope Test_W8CT34_base_200000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_200000_at_Oracle:
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $10,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $10,000.00)

#[test]
declaration scope Test_W8CT34_base_200000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_200000_above_Oracle:
  definition result.reduced_taxable_base equals $200,000.01
  definition result.theoretical_taxable_base equals $200,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $10,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $10,000.00)

#[test]
declaration scope Test_W8CT34_base_600000_below_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_600000_below_Oracle:
  definition result.reduced_taxable_base equals $599,999.99
  definition result.theoretical_taxable_base equals $599,999.99
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $38,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $38,000.00)

#[test]
declaration scope Test_W8CT34_base_600000_at_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_600000_at_Oracle:
  definition result.reduced_taxable_base equals $600,000.00
  definition result.theoretical_taxable_base equals $600,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $38,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $38,000.00)

#[test]
declaration scope Test_W8CT34_base_600000_above_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_base_600000_above_Oracle:
  definition result.reduced_taxable_base equals $600,000.01
  definition result.theoretical_taxable_base equals $600,000.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $38,000.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $38,000.00)

#[test]
declaration scope Test_W8CT34_reduced_tail_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_reduced_tail_Oracle:
  definition result.reduced_taxable_base equals $700,000.00
  definition result.theoretical_taxable_base equals $700,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.applicable_scale = [
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $0.00
      -- bracket_width: Present content $200,000.00
      -- applicable_rate: 0.05
    };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $200,000.00
      -- bracket_width: Present content $400,000.00
      -- applicable_rate: 0.07
    };
    Fiscal_math.ScaleBracket {
      -- bracket_floor: $600,000.00
      -- bracket_width: Absent
      -- applicable_rate: 0.09
    }])
  assertion (result.gross_tax = $47,000.00)
  assertion (result.multiplier_coefficient = 1.2)
  assertion (result.tax_liability = $56,400.00)

#[test]
declaration scope Test_W8CT34_reduced_zero_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_reduced_zero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8CT34_reduced_cent_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_reduced_cent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8CT34_deed_before_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_deed_before_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-02-27|
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $2,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $2,500.00)

#[test]
declaration scope Test_W8CT34_deed_deadline_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_deed_deadline_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-02-28|
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $2,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $2,500.00)

#[test]
declaration scope Test_W8CT34_deed_late_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_deed_late_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-03-01|
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_constitutive_deed_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_constitutive_deed_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals true
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-03-01|
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $2,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $2,500.00)

#[test]
declaration scope Test_W8CT34_excluded_insurance_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_excluded_insurance_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals true
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.0)
  assertion (result.tax_liability = $3,500.00)

#[test]
declaration scope Test_W8CT34_third_group_deed_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_third_group_deed_Oracle:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-02-01|
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $3,500.00)
  assertion (result.multiplier_coefficient = 1.5882)
  assertion (result.tax_liability = $5,558.70)
```

## Redondeo único (ADR 003 §3.d)

Con el 7 % y el coeficiente 2, la cuota de 0,04 € es 0,0056 €.
Para 0,03 € de una base teórica de 0,08 €, resulta 0,0056 × 2 × 3/8 = 0,0042 €.
En la escala reducida, 0,09 × 5 % × 1,15 = 0,005175 €.

```catala
#[test]
declaration scope Test_W8CT34_four_cents_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_four_cents_Oracle:
  definition result.reduced_taxable_base equals $0.04
  definition result.theoretical_taxable_base equals $0.04
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 2.0)
  assertion (result.tax_liability = $0.01)

#[test]
declaration scope Test_W8CT34_prorated_three_cents_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_prorated_three_cents_Oracle:
  definition result.reduced_taxable_base equals $0.03
  definition result.theoretical_taxable_base equals $0.08
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.01)
  assertion (result.multiplier_coefficient = 2.0)
  assertion (result.tax_liability = $0.00)

#[test]
declaration scope Test_W8CT34_reduced_nine_cents_Oracle:
  result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Test_W8CT34_reduced_nine_cents_Oracle:
  definition result.reduced_taxable_base equals $0.09
  definition result.theoretical_taxable_base equals $0.09
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion (result.gross_tax = $0.00)
  assertion (result.multiplier_coefficient = 1.15)
  assertion (result.tax_liability = $0.01)
```
