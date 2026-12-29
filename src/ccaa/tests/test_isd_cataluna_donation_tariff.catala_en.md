> Using Isd_cataluna_donation_tariff
> Using Fiscal_math
> Using Isd_state_tariff_and_tax

# W8-CT-34 — Pruebas del Coder

```catala
#[test]
declaration scope Ct34General0Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General0Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34General0At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34General0Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34General50000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General50000Below:
  definition result.reduced_taxable_base equals $49,999.99
  definition result.theoretical_taxable_base equals $49,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $3,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,500.00

#[test]
declaration scope Ct34General50000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General50000At:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $50,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $3,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,500.00

#[test]
declaration scope Ct34General50000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General50000Above:
  definition result.reduced_taxable_base equals $50,000.01
  definition result.theoretical_taxable_base equals $50,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $3,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $3,500.00

#[test]
declaration scope Ct34General150000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General150000Below:
  definition result.reduced_taxable_base equals $149,999.99
  definition result.theoretical_taxable_base equals $149,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $14,500.00

#[test]
declaration scope Ct34General150000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General150000At:
  definition result.reduced_taxable_base equals $150,000.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $14,500.00

#[test]
declaration scope Ct34General150000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General150000Above:
  definition result.reduced_taxable_base equals $150,000.01
  definition result.theoretical_taxable_base equals $150,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $14,500.00

#[test]
declaration scope Ct34General400000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General400000Below:
  definition result.reduced_taxable_base equals $399,999.99
  definition result.theoretical_taxable_base equals $399,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $57,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $57,000.00

#[test]
declaration scope Ct34General400000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General400000At:
  definition result.reduced_taxable_base equals $400,000.00
  definition result.theoretical_taxable_base equals $400,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $57,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $57,000.00

#[test]
declaration scope Ct34General400000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General400000Above:
  definition result.reduced_taxable_base equals $400,000.01
  definition result.theoretical_taxable_base equals $400,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $57,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $57,000.00

#[test]
declaration scope Ct34General800000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General800000Below:
  definition result.reduced_taxable_base equals $799,999.99
  definition result.theoretical_taxable_base equals $799,999.99
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $153,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $153,000.00

#[test]
declaration scope Ct34General800000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General800000At:
  definition result.reduced_taxable_base equals $800,000.00
  definition result.theoretical_taxable_base equals $800,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $153,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $153,000.00

#[test]
declaration scope Ct34General800000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34General800000Above:
  definition result.reduced_taxable_base equals $800,000.01
  definition result.theoretical_taxable_base equals $800,000.01
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $153,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $153,000.00

#[test]
declaration scope Ct34Wealth500000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth500000Below:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $499,999.99
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct34Wealth500000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth500000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct34Wealth500000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth500000Above:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $500,000.01
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00

#[test]
declaration scope Ct34Wealth2000000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth2000000Below:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $1,999,999.99
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00

#[test]
declaration scope Ct34Wealth2000000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth2000000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.1
  assertion result.tax_liability = $9,900.00

#[test]
declaration scope Ct34Wealth2000000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth2000000Above:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $2,000,000.01
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.15
  assertion result.tax_liability = $10,350.00

#[test]
declaration scope Ct34Wealth4000000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth4000000Below:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $3,999,999.99
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.15
  assertion result.tax_liability = $10,350.00

#[test]
declaration scope Ct34Wealth4000000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth4000000At:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.15
  assertion result.tax_liability = $10,350.00

#[test]
declaration scope Ct34Wealth4000000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Wealth4000000Above:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_liability = $10,800.00

#[test]
declaration scope Ct34GroupThree:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34GroupThree:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $14,293.80

#[test]
declaration scope Ct34GroupFour:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34GroupFour:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $5,000,000.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $18,000.00

#[test]
declaration scope Ct34Accumulation:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Accumulation:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $150,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $14,500.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $7,676.30

#[test]
declaration scope Ct34NoDivisor:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34NoDivisor:
  definition result.reduced_taxable_base equals $50,000.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34Cent:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Cent:
  definition result.reduced_taxable_base equals $0.08
  definition result.theoretical_taxable_base equals $0.08
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.01
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.01

#[test]
declaration scope Ct34Reduced0Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced0Below:
  definition result.reduced_taxable_base equals -$0.01
  definition result.theoretical_taxable_base equals -$0.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34Reduced0At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced0At:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34Reduced0Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced0Above:
  definition result.reduced_taxable_base equals $0.01
  definition result.theoretical_taxable_base equals $0.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34Reduced200000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced200000Below:
  definition result.reduced_taxable_base equals $199,999.99
  definition result.theoretical_taxable_base equals $199,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $10,000.00

#[test]
declaration scope Ct34Reduced200000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced200000At:
  definition result.reduced_taxable_base equals $200,000.00
  definition result.theoretical_taxable_base equals $200,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $10,000.00

#[test]
declaration scope Ct34Reduced200000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced200000Above:
  definition result.reduced_taxable_base equals $200,000.01
  definition result.theoretical_taxable_base equals $200,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $10,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $10,000.00

#[test]
declaration scope Ct34Reduced600000Below:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced600000Below:
  definition result.reduced_taxable_base equals $599,999.99
  definition result.theoretical_taxable_base equals $599,999.99
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $38,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $38,000.00

#[test]
declaration scope Ct34Reduced600000At:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced600000At:
  definition result.reduced_taxable_base equals $600,000.00
  definition result.theoretical_taxable_base equals $600,000.00
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $38,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $38,000.00

#[test]
declaration scope Ct34Reduced600000Above:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Reduced600000Above:
  definition result.reduced_taxable_base equals $600,000.01
  definition result.theoretical_taxable_base equals $600,000.01
  definition result.relationship_group equals GroupI
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $38,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $38,000.00

#[test]
declaration scope Ct34DeedBefore:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34DeedBefore:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-02-27|
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $5,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $5,000.00

#[test]
declaration scope Ct34DeedAt:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34DeedAt:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-02-28|
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $5,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $5,000.00

#[test]
declaration scope Ct34DeedAfter:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34DeedAfter:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Present content |2026-03-01|
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct34Constitutive:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Constitutive:
  definition result.reduced_taxable_base equals $700,000.00
  definition result.theoretical_taxable_base equals $700,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals true
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $47,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $47,000.00

#[test]
declaration scope Ct34MissingDeedDate:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34MissingDeedDate:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals true
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct34Insurance:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Insurance:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals true
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $9,000.00

#[test]
declaration scope Ct34Distant:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34Distant:
  definition result.reduced_taxable_base equals $100,000.00
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $14,293.80
```

```catala
#[test]
declaration scope Ct34HighestRate:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34HighestRate:
  definition result.reduced_taxable_base equals $900,000.00
  definition result.theoretical_taxable_base equals $900,000.00
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $185,000.00
  assertion result.multiplier_coefficient = 1.0
  assertion result.tax_liability = $185,000.00
```

```catala
#[test]
declaration scope Ct34FractionalAllocation:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34FractionalAllocation:
  definition result.reduced_taxable_base equals $0.04
  definition result.theoretical_taxable_base equals $100,000.00
  definition result.relationship_group equals GroupIII
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $9,000.00
  assertion result.multiplier_coefficient = 1.5882
  assertion result.tax_liability = $0.01
```

## Redondeo único (ADR 003 §3.d)

La cuota tributaria cruza el medio céntimo entre 0,03 € y 0,04 € de base.
Con 0,08 € de base, redondear primero la íntegra duplicaría la cuota tributaria.

```catala
#[test]
declaration scope Ct34BelowHalfCent:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34BelowHalfCent:
  definition result.reduced_taxable_base equals $0.03
  definition result.theoretical_taxable_base equals $0.03
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.00

#[test]
declaration scope Ct34AboveHalfCent:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34AboveHalfCent:
  definition result.reduced_taxable_base equals $0.04
  definition result.theoretical_taxable_base equals $0.04
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.01

#[test]
declaration scope Ct34RoundedGrossUp:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34RoundedGrossUp:
  definition result.reduced_taxable_base equals $0.08
  definition result.theoretical_taxable_base equals $0.08
  definition result.relationship_group equals GroupIV
  definition result.preexisting_wealth equals $0.00
  definition result.judicial_ruling equals false
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.01
  assertion result.multiplier_coefficient = 2.0
  assertion result.tax_liability = $0.01

#[test]
declaration scope Ct34ReducedAboveHalfCent:
  output result scope Isd_cataluna_donation_tariff.CataloniaIsdDonationTariff

scope Ct34ReducedAboveHalfCent:
  definition result.reduced_taxable_base equals $0.09
  definition result.theoretical_taxable_base equals $0.09
  definition result.relationship_group equals GroupII
  definition result.preexisting_wealth equals $4,000,000.01
  definition result.judicial_ruling equals true
  definition result.public_deed equals false
  definition result.deed_required_for_validity equals false
  definition result.delivery_or_contract_date equals |2026-01-31|
  definition result.deed_date equals Absent
  definition result.excluded_insurance equals false
  assertion result.gross_tax = $0.00
  assertion result.multiplier_coefficient = 1.2
  assertion result.tax_liability = $0.01
```
