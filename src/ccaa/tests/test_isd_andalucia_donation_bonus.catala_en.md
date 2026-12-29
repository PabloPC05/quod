> Using Isd_andalucia_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-AN-09 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_GroupI:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_GroupI:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupI
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_GroupII:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_GroupII:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_GroupIII:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_GroupIII:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_GroupIV:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_GroupIV:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupIV
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_StateAt:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_StateAt:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_StateAbove:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_StateAbove:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.01
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $0.99

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Zero:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Zero:
  definition result.current_tax_exact equals 0.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Cent:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Cent:
  definition result.current_tax_exact equals 0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.01
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_SmallAmount:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_SmallAmount:
  definition result.current_tax_exact equals 0.05
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.05
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Unrounded:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Unrounded:
  definition result.current_tax_exact equals 100.006
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.01
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_SubcentTax:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_SubcentTax:
  definition result.current_tax_exact equals 0.4999
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.49
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_HalfCentNet:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_HalfCentNet:
  definition result.current_tax_exact equals 0.50
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.50
  assertion result.net_tax = $0.01

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Limited:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Limited:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $50.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $50.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Exhausted:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Exhausted:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $101.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_NoBonusAfterState:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_NoBonusAfterState:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $75.00
  definition result.relationship_group equals GroupIII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $25.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_CurrentBelow:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_CurrentBelow:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $4,999.99
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_AggregateBelow:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_AggregateBelow:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $3,999.99
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_CurrentAt:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_CurrentAt:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_AggregateAt:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_AggregateAt:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $4,000.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_CurrentAbove:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_CurrentAbove:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_AggregateAbove:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_AggregateAbove:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $1,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $4,000.01
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_HistoryBefore:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_HistoryBefore:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals if |2023-01-30| >= (Date.sub_round_down of |2026-01-31|, 3 year) then $0.01 else $0
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_HistoryAnniversary:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_HistoryAnniversary:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals if |2023-01-31| >= (Date.sub_round_down of |2026-01-31|, 3 year) then $0.01 else $0
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_HistoryAfter:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_HistoryAfter:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals if |2023-02-01| >= (Date.sub_round_down of |2026-01-31|, 3 year) then $0.01 else $0
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_NoneSpontaneous:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_NoneSpontaneous:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 0%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Partial:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Partial:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 25%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $24.75
  assertion result.net_tax = $75.25

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_PartialLimit:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_PartialLimit:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $80.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 25%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $20.00
  assertion result.net_tax = $0.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_PartialHalf:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_PartialHalf:
  definition result.current_tax_exact equals 1.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 50%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.50
  assertion result.net_tax = $0.51

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Constitutive:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Constitutive:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $6,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals true
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_NonSimultaneous:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_NonSimultaneous:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $6,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-02-01|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Simultaneous:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Simultaneous:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $6,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_OnlyAggregateRequiresDeed:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_OnlyAggregateRequiresDeed:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.01
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Cash:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Cash:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Missing_source_of_funds_proven:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Missing_source_of_funds_proven:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_Missing_source_of_funds_declared:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_Missing_source_of_funds_declared:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_CashWithoutSimultaneity:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_CashWithoutSimultaneity:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-02-15|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_ConstitutiveCashWithoutOrigin:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_ConstitutiveCashWithoutOrigin:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $6,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals true
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentBefore:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentBefore:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-30|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentSame:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentSame:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentEve:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentEve:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-02-27|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentLimit:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentLimit:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-02-28|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $99.00
  assertion result.net_tax = $1.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentLate:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentLate:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-03-01|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentsNoDocument:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentsNoDocument:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentsSeparate:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentsSeparate:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-01-31|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals true
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals true
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_InstallmentsBelowLimit:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_InstallmentsBelowLimit:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals false
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00

#[test]
declaration scope Test_W8AN09_Coder_DonationBonus_UnprovenInstallments:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Coder_DonationBonus_UnprovenInstallments:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.01
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Present content |2026-02-28|
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals true
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals true
  definition result.cash_installments equals true
  definition result.single_deed_all_installments equals true
  assertion result.regional_bonus_amount = $0.00
  assertion result.net_tax = $100.00
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN09_Coder_DonationBonus_StateBelow:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Reject_W8AN09_Coder_DonationBonus_StateBelow:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals -$0.01
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false

declaration scope Reject_W8AN09_Coder_DonationBonus_NegativeTax:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Reject_W8AN09_Coder_DonationBonus_NegativeTax:
  definition result.current_tax_exact equals -0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false

declaration scope Reject_W8AN09_Coder_DonationBonus_ExcessShare:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Reject_W8AN09_Coder_DonationBonus_ExcessShare:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100.01%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals $0.00
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false

declaration scope Reject_W8AN09_Coder_DonationBonus_NegativeHistory:
  output result scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Reject_W8AN09_Coder_DonationBonus_NegativeHistory:
  definition result.current_tax_exact equals 100.0
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals GroupII
  definition result.taxable_base equals $5,000.00
  definition result.spontaneous_share equals 100%
  definition result.constitutive_public_document equals false
  definition result.previous_non_formal_gifts equals -$0.01
  definition result.public_document_date equals Absent
  definition result.delivery_date equals |2026-01-31|
  definition result.simultaneous_delivery equals false
  definition result.cash_or_article_12_assets equals false
  definition result.source_of_funds_proven equals false
  definition result.source_of_funds_declared equals false
  definition result.cash_installments equals false
  definition result.single_deed_all_installments equals false
```
