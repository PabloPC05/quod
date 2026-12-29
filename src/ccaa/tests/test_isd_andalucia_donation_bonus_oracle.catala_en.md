> Using Isd_andalucia_donation_bonus
> Using Isd_state_tariff_and_tax

# W8-AN-09 · Oracle · Donaciones · espontaneidad y documento público

Ley 5/2021, art. 40 y ADR 083 §§1 y 3. El expediente aporta el grupo efectivo,
la cuota exacta y el historial de la misma pareja depurado de títulos constitutivos.
Se distingue la suma trienal de la base del acto actual.

Una fracción espontánea del 40 % da 39,60 € sobre 100 €. Con fracciones del
98,99 %, 99 % y 99,01 % las bonificaciones exactas son 98,0001, 98,01 y 98,0199 €.

```catala
#[test]
declaration scope Test_W8AN09_Share_Oracle:
  none_declared scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  partial scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  full scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  third scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  fourth scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  below scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  equal scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  above scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Share_Oracle:
  definition none_declared.current_tax_exact equals 100.0
  definition none_declared.state_deductions equals $0.00
  definition none_declared.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition none_declared.taxable_base equals $5,000.00
  definition none_declared.spontaneous_share equals 0.0
  definition none_declared.constitutive_public_document equals false
  definition none_declared.previous_non_formal_gifts equals $0.00
  definition none_declared.public_document_date equals Absent
  definition none_declared.delivery_date equals |2026-01-31|
  definition none_declared.simultaneous_delivery equals false
  definition none_declared.cash_or_article_12_assets equals false
  definition none_declared.source_of_funds_proven equals false
  definition none_declared.source_of_funds_declared equals false
  definition none_declared.cash_installments equals false
  definition none_declared.single_deed_all_installments equals false
  assertion none_declared.regional_bonus_amount = $0.00
  assertion none_declared.net_tax = $100.00

  definition partial.current_tax_exact equals 100.0
  definition partial.state_deductions equals $0.00
  definition partial.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition partial.taxable_base equals $5,000.00
  definition partial.spontaneous_share equals 0.40
  definition partial.constitutive_public_document equals false
  definition partial.previous_non_formal_gifts equals $0.00
  definition partial.public_document_date equals Absent
  definition partial.delivery_date equals |2026-01-31|
  definition partial.simultaneous_delivery equals false
  definition partial.cash_or_article_12_assets equals false
  definition partial.source_of_funds_proven equals false
  definition partial.source_of_funds_declared equals false
  definition partial.cash_installments equals false
  definition partial.single_deed_all_installments equals false
  assertion partial.regional_bonus_amount = $39.60
  assertion partial.net_tax = $60.40

  definition full.current_tax_exact equals 100.0
  definition full.state_deductions equals $0.00
  definition full.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition full.taxable_base equals $5,000.00
  definition full.spontaneous_share equals 1.0
  definition full.constitutive_public_document equals false
  definition full.previous_non_formal_gifts equals $0.00
  definition full.public_document_date equals Absent
  definition full.delivery_date equals |2026-01-31|
  definition full.simultaneous_delivery equals false
  definition full.cash_or_article_12_assets equals false
  definition full.source_of_funds_proven equals false
  definition full.source_of_funds_declared equals false
  definition full.cash_installments equals false
  definition full.single_deed_all_installments equals false
  assertion full.regional_bonus_amount = $99.00
  assertion full.net_tax = $1.00

  definition third.current_tax_exact equals 100.0
  definition third.state_deductions equals $0.00
  definition third.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition third.taxable_base equals $5,000.00
  definition third.spontaneous_share equals 1.0
  definition third.constitutive_public_document equals false
  definition third.previous_non_formal_gifts equals $0.00
  definition third.public_document_date equals Absent
  definition third.delivery_date equals |2026-01-31|
  definition third.simultaneous_delivery equals false
  definition third.cash_or_article_12_assets equals false
  definition third.source_of_funds_proven equals false
  definition third.source_of_funds_declared equals false
  definition third.cash_installments equals false
  definition third.single_deed_all_installments equals false
  assertion third.regional_bonus_amount = $0.00
  assertion third.net_tax = $100.00

  definition fourth.current_tax_exact equals 100.0
  definition fourth.state_deductions equals $0.00
  definition fourth.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition fourth.taxable_base equals $5,000.00
  definition fourth.spontaneous_share equals 1.0
  definition fourth.constitutive_public_document equals false
  definition fourth.previous_non_formal_gifts equals $0.00
  definition fourth.public_document_date equals Absent
  definition fourth.delivery_date equals |2026-01-31|
  definition fourth.simultaneous_delivery equals false
  definition fourth.cash_or_article_12_assets equals false
  definition fourth.source_of_funds_proven equals false
  definition fourth.source_of_funds_declared equals false
  definition fourth.cash_installments equals false
  definition fourth.single_deed_all_installments equals false
  assertion fourth.regional_bonus_amount = $0.00
  assertion fourth.net_tax = $100.00

  definition below.current_tax_exact equals 100.0
  definition below.state_deductions equals $0.00
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition below.taxable_base equals $5,000.00
  definition below.spontaneous_share equals 0.9899
  definition below.constitutive_public_document equals false
  definition below.previous_non_formal_gifts equals $0.00
  definition below.public_document_date equals Absent
  definition below.delivery_date equals |2026-01-31|
  definition below.simultaneous_delivery equals false
  definition below.cash_or_article_12_assets equals false
  definition below.source_of_funds_proven equals false
  definition below.source_of_funds_declared equals false
  definition below.cash_installments equals false
  definition below.single_deed_all_installments equals false
  assertion below.regional_bonus_amount = $98.00
  assertion below.net_tax = $2.00

  definition equal.current_tax_exact equals 100.0
  definition equal.state_deductions equals $0.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition equal.taxable_base equals $5,000.00
  definition equal.spontaneous_share equals 0.99
  definition equal.constitutive_public_document equals false
  definition equal.previous_non_formal_gifts equals $0.00
  definition equal.public_document_date equals Absent
  definition equal.delivery_date equals |2026-01-31|
  definition equal.simultaneous_delivery equals false
  definition equal.cash_or_article_12_assets equals false
  definition equal.source_of_funds_proven equals false
  definition equal.source_of_funds_declared equals false
  definition equal.cash_installments equals false
  definition equal.single_deed_all_installments equals false
  assertion equal.regional_bonus_amount = $98.01
  assertion equal.net_tax = $1.99

  definition above.current_tax_exact equals 100.0
  definition above.state_deductions equals $0.00
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition above.taxable_base equals $5,000.00
  definition above.spontaneous_share equals 0.9901
  definition above.constitutive_public_document equals false
  definition above.previous_non_formal_gifts equals $0.00
  definition above.public_document_date equals Absent
  definition above.delivery_date equals |2026-01-31|
  definition above.simultaneous_delivery equals false
  definition above.cash_or_article_12_assets equals false
  definition above.source_of_funds_proven equals false
  definition above.source_of_funds_declared equals false
  definition above.cash_installments equals false
  definition above.single_deed_all_installments equals false
  assertion above.regional_bonus_amount = $98.02
  assertion above.net_tax = $1.98
```

El 99 % de la mitad de 100 € son 49,50 €. Tras deducir 60 € quedan solo 40 €.
La cuota y el beneficio se mantienen en decimal hasta cada resultado.

```catala
#[test]
declaration scope Test_W8AN09_Deductions_Oracle:
  zero scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  cent scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  fraction scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  half scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  partial scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  capped scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  one_cent_left scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  exhausted scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  excess scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Deductions_Oracle:
  definition zero.current_tax_exact equals 0.0
  definition zero.state_deductions equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition zero.taxable_base equals $0.00
  definition zero.spontaneous_share equals 1.0
  definition zero.constitutive_public_document equals false
  definition zero.previous_non_formal_gifts equals $0.00
  definition zero.public_document_date equals Absent
  definition zero.delivery_date equals |2026-01-31|
  definition zero.simultaneous_delivery equals false
  definition zero.cash_or_article_12_assets equals false
  definition zero.source_of_funds_proven equals false
  definition zero.source_of_funds_declared equals false
  definition zero.cash_installments equals false
  definition zero.single_deed_all_installments equals false
  assertion zero.regional_bonus_amount = $0.00
  assertion zero.net_tax = $0.00

  definition cent.current_tax_exact equals 0.01
  definition cent.state_deductions equals $0.00
  definition cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cent.taxable_base equals $0.01
  definition cent.spontaneous_share equals 1.0
  definition cent.constitutive_public_document equals false
  definition cent.previous_non_formal_gifts equals $0.00
  definition cent.public_document_date equals Absent
  definition cent.delivery_date equals |2026-01-31|
  definition cent.simultaneous_delivery equals false
  definition cent.cash_or_article_12_assets equals false
  definition cent.source_of_funds_proven equals false
  definition cent.source_of_funds_declared equals false
  definition cent.cash_installments equals false
  definition cent.single_deed_all_installments equals false
  assertion cent.regional_bonus_amount = $0.01
  assertion cent.net_tax = $0.00

  definition fraction.current_tax_exact equals 1.005
  definition fraction.state_deductions equals $0.00
  definition fraction.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition fraction.taxable_base equals $5,000.00
  definition fraction.spontaneous_share equals 1.0
  definition fraction.constitutive_public_document equals false
  definition fraction.previous_non_formal_gifts equals $0.00
  definition fraction.public_document_date equals Absent
  definition fraction.delivery_date equals |2026-01-31|
  definition fraction.simultaneous_delivery equals false
  definition fraction.cash_or_article_12_assets equals false
  definition fraction.source_of_funds_proven equals false
  definition fraction.source_of_funds_declared equals false
  definition fraction.cash_installments equals false
  definition fraction.single_deed_all_installments equals false
  assertion fraction.regional_bonus_amount = $0.99
  assertion fraction.net_tax = $0.01

  definition half.current_tax_exact equals 0.50
  definition half.state_deductions equals $0.00
  definition half.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition half.taxable_base equals $5,000.00
  definition half.spontaneous_share equals 1.0
  definition half.constitutive_public_document equals false
  definition half.previous_non_formal_gifts equals $0.00
  definition half.public_document_date equals Absent
  definition half.delivery_date equals |2026-01-31|
  definition half.simultaneous_delivery equals false
  definition half.cash_or_article_12_assets equals false
  definition half.source_of_funds_proven equals false
  definition half.source_of_funds_declared equals false
  definition half.cash_installments equals false
  definition half.single_deed_all_installments equals false
  assertion half.regional_bonus_amount = $0.50
  assertion half.net_tax = $0.01

  definition partial.current_tax_exact equals 100.0
  definition partial.state_deductions equals $20.00
  definition partial.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition partial.taxable_base equals $5,000.00
  definition partial.spontaneous_share equals 0.5
  definition partial.constitutive_public_document equals false
  definition partial.previous_non_formal_gifts equals $0.00
  definition partial.public_document_date equals Absent
  definition partial.delivery_date equals |2026-01-31|
  definition partial.simultaneous_delivery equals false
  definition partial.cash_or_article_12_assets equals false
  definition partial.source_of_funds_proven equals false
  definition partial.source_of_funds_declared equals false
  definition partial.cash_installments equals false
  definition partial.single_deed_all_installments equals false
  assertion partial.regional_bonus_amount = $49.50
  assertion partial.net_tax = $30.50

  definition capped.current_tax_exact equals 100.0
  definition capped.state_deductions equals $60.00
  definition capped.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition capped.taxable_base equals $5,000.00
  definition capped.spontaneous_share equals 0.5
  definition capped.constitutive_public_document equals false
  definition capped.previous_non_formal_gifts equals $0.00
  definition capped.public_document_date equals Absent
  definition capped.delivery_date equals |2026-01-31|
  definition capped.simultaneous_delivery equals false
  definition capped.cash_or_article_12_assets equals false
  definition capped.source_of_funds_proven equals false
  definition capped.source_of_funds_declared equals false
  definition capped.cash_installments equals false
  definition capped.single_deed_all_installments equals false
  assertion capped.regional_bonus_amount = $40.00
  assertion capped.net_tax = $0.00

  definition one_cent_left.current_tax_exact equals 100.0
  definition one_cent_left.state_deductions equals ($100.00 + (-$0.01))
  definition one_cent_left.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition one_cent_left.taxable_base equals $5,000.00
  definition one_cent_left.spontaneous_share equals 1.0
  definition one_cent_left.constitutive_public_document equals false
  definition one_cent_left.previous_non_formal_gifts equals $0.00
  definition one_cent_left.public_document_date equals Absent
  definition one_cent_left.delivery_date equals |2026-01-31|
  definition one_cent_left.simultaneous_delivery equals false
  definition one_cent_left.cash_or_article_12_assets equals false
  definition one_cent_left.source_of_funds_proven equals false
  definition one_cent_left.source_of_funds_declared equals false
  definition one_cent_left.cash_installments equals false
  definition one_cent_left.single_deed_all_installments equals false
  assertion one_cent_left.regional_bonus_amount = $0.01
  assertion one_cent_left.net_tax = $0.00

  definition exhausted.current_tax_exact equals 100.0
  definition exhausted.state_deductions equals $100.00
  definition exhausted.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition exhausted.taxable_base equals $5,000.00
  definition exhausted.spontaneous_share equals 1.0
  definition exhausted.constitutive_public_document equals false
  definition exhausted.previous_non_formal_gifts equals $0.00
  definition exhausted.public_document_date equals Absent
  definition exhausted.delivery_date equals |2026-01-31|
  definition exhausted.simultaneous_delivery equals false
  definition exhausted.cash_or_article_12_assets equals false
  definition exhausted.source_of_funds_proven equals false
  definition exhausted.source_of_funds_declared equals false
  definition exhausted.cash_installments equals false
  definition exhausted.single_deed_all_installments equals false
  assertion exhausted.regional_bonus_amount = $0.00
  assertion exhausted.net_tax = $0.00

  definition excess.current_tax_exact equals 100.0
  definition excess.state_deductions equals $100.01
  definition excess.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition excess.taxable_base equals $5,000.00
  definition excess.spontaneous_share equals 1.0
  definition excess.constitutive_public_document equals false
  definition excess.previous_non_formal_gifts equals $0.00
  definition excess.public_document_date equals Absent
  definition excess.delivery_date equals |2026-01-31|
  definition excess.simultaneous_delivery equals false
  definition excess.cash_or_article_12_assets equals false
  definition excess.source_of_funds_proven equals false
  definition excess.source_of_funds_declared equals false
  definition excess.cash_installments equals false
  definition excess.single_deed_all_installments equals false
  assertion excess.regional_bonus_amount = $0.00
  assertion excess.net_tax = $0.00
```

Sin documento público, el céntimo por encima de 5.000 € activa la exigencia de forma.

```catala
#[test]
declaration scope Test_W8AN09_Threshold_Oracle:
  below scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  equal scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  above scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  cash_below scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  cash_equal scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  cash_above scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Threshold_Oracle:
  definition below.current_tax_exact equals 100.0
  definition below.state_deductions equals $0.00
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition below.taxable_base equals $4,999.99
  definition below.spontaneous_share equals 1.0
  definition below.constitutive_public_document equals false
  definition below.previous_non_formal_gifts equals $0.00
  definition below.public_document_date equals Absent
  definition below.delivery_date equals |2026-01-31|
  definition below.simultaneous_delivery equals false
  definition below.cash_or_article_12_assets equals false
  definition below.source_of_funds_proven equals false
  definition below.source_of_funds_declared equals false
  definition below.cash_installments equals false
  definition below.single_deed_all_installments equals false
  assertion below.regional_bonus_amount = $99.00
  assertion below.net_tax = $1.00

  definition equal.current_tax_exact equals 100.0
  definition equal.state_deductions equals $0.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition equal.taxable_base equals $5,000.00
  definition equal.spontaneous_share equals 1.0
  definition equal.constitutive_public_document equals false
  definition equal.previous_non_formal_gifts equals $0.00
  definition equal.public_document_date equals Absent
  definition equal.delivery_date equals |2026-01-31|
  definition equal.simultaneous_delivery equals false
  definition equal.cash_or_article_12_assets equals false
  definition equal.source_of_funds_proven equals false
  definition equal.source_of_funds_declared equals false
  definition equal.cash_installments equals false
  definition equal.single_deed_all_installments equals false
  assertion equal.regional_bonus_amount = $99.00
  assertion equal.net_tax = $1.00

  definition above.current_tax_exact equals 100.0
  definition above.state_deductions equals $0.00
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition above.taxable_base equals $5,000.01
  definition above.spontaneous_share equals 1.0
  definition above.constitutive_public_document equals false
  definition above.previous_non_formal_gifts equals $0.00
  definition above.public_document_date equals Absent
  definition above.delivery_date equals |2026-01-31|
  definition above.simultaneous_delivery equals false
  definition above.cash_or_article_12_assets equals false
  definition above.source_of_funds_proven equals false
  definition above.source_of_funds_declared equals false
  definition above.cash_installments equals false
  definition above.single_deed_all_installments equals false
  assertion above.regional_bonus_amount = $0.00
  assertion above.net_tax = $100.00

  definition cash_below.current_tax_exact equals 100.0
  definition cash_below.state_deductions equals $0.00
  definition cash_below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cash_below.taxable_base equals $4,999.99
  definition cash_below.spontaneous_share equals 1.0
  definition cash_below.constitutive_public_document equals false
  definition cash_below.previous_non_formal_gifts equals $0.00
  definition cash_below.public_document_date equals Absent
  definition cash_below.delivery_date equals |2026-01-31|
  definition cash_below.simultaneous_delivery equals false
  definition cash_below.cash_or_article_12_assets equals true
  definition cash_below.source_of_funds_proven equals false
  definition cash_below.source_of_funds_declared equals false
  definition cash_below.cash_installments equals false
  definition cash_below.single_deed_all_installments equals false
  assertion cash_below.regional_bonus_amount = $99.00
  assertion cash_below.net_tax = $1.00

  definition cash_equal.current_tax_exact equals 100.0
  definition cash_equal.state_deductions equals $0.00
  definition cash_equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cash_equal.taxable_base equals $5,000.00
  definition cash_equal.spontaneous_share equals 1.0
  definition cash_equal.constitutive_public_document equals false
  definition cash_equal.previous_non_formal_gifts equals $0.00
  definition cash_equal.public_document_date equals Absent
  definition cash_equal.delivery_date equals |2026-01-31|
  definition cash_equal.simultaneous_delivery equals false
  definition cash_equal.cash_or_article_12_assets equals true
  definition cash_equal.source_of_funds_proven equals false
  definition cash_equal.source_of_funds_declared equals false
  definition cash_equal.cash_installments equals false
  definition cash_equal.single_deed_all_installments equals false
  assertion cash_equal.regional_bonus_amount = $99.00
  assertion cash_equal.net_tax = $1.00

  definition cash_above.current_tax_exact equals 100.0
  definition cash_above.state_deductions equals $0.00
  definition cash_above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cash_above.taxable_base equals $5,000.01
  definition cash_above.spontaneous_share equals 1.0
  definition cash_above.constitutive_public_document equals false
  definition cash_above.previous_non_formal_gifts equals $0.00
  definition cash_above.public_document_date equals Absent
  definition cash_above.delivery_date equals |2026-01-31|
  definition cash_above.simultaneous_delivery equals false
  definition cash_above.cash_or_article_12_assets equals true
  definition cash_above.source_of_funds_proven equals false
  definition cash_above.source_of_funds_declared equals false
  definition cash_above.cash_installments equals false
  definition cash_above.single_deed_all_installments equals false
  assertion cash_above.regional_bonus_amount = $0.00
  assertion cash_above.net_tax = $100.00
```

Entrega el 31 de enero de 2026. Para 1.100 € anteriores se excluye el 30 de enero
de 2023 y se incluyen el 31 y el 1 de febrero. Un título previo constitutivo queda
fuera. Con 4.000 € actuales en metálico y 1.100 € previos se exige solo la letra a).

```catala
#[test]
declaration scope Test_W8AN09_History_Oracle:
  below scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  equal scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  above scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  outside scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  anniversary scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  inside scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  prior_constitutive scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  cash_current_only scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_History_Oracle:
  definition below.current_tax_exact equals 100.0
  definition below.state_deductions equals $0.00
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition below.taxable_base equals $4,000.00
  definition below.spontaneous_share equals 1.0
  definition below.constitutive_public_document equals false
  definition below.previous_non_formal_gifts equals $999.99
  definition below.public_document_date equals Absent
  definition below.delivery_date equals |2026-01-31|
  definition below.simultaneous_delivery equals false
  definition below.cash_or_article_12_assets equals false
  definition below.source_of_funds_proven equals false
  definition below.source_of_funds_declared equals false
  definition below.cash_installments equals false
  definition below.single_deed_all_installments equals false
  assertion below.regional_bonus_amount = $99.00
  assertion below.net_tax = $1.00

  definition equal.current_tax_exact equals 100.0
  definition equal.state_deductions equals $0.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition equal.taxable_base equals $4,000.00
  definition equal.spontaneous_share equals 1.0
  definition equal.constitutive_public_document equals false
  definition equal.previous_non_formal_gifts equals $1,000.00
  definition equal.public_document_date equals Absent
  definition equal.delivery_date equals |2026-01-31|
  definition equal.simultaneous_delivery equals false
  definition equal.cash_or_article_12_assets equals false
  definition equal.source_of_funds_proven equals false
  definition equal.source_of_funds_declared equals false
  definition equal.cash_installments equals false
  definition equal.single_deed_all_installments equals false
  assertion equal.regional_bonus_amount = $99.00
  assertion equal.net_tax = $1.00

  definition above.current_tax_exact equals 100.0
  definition above.state_deductions equals $0.00
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition above.taxable_base equals $4,000.00
  definition above.spontaneous_share equals 1.0
  definition above.constitutive_public_document equals false
  definition above.previous_non_formal_gifts equals $1,000.01
  definition above.public_document_date equals Absent
  definition above.delivery_date equals |2026-01-31|
  definition above.simultaneous_delivery equals false
  definition above.cash_or_article_12_assets equals false
  definition above.source_of_funds_proven equals false
  definition above.source_of_funds_declared equals false
  definition above.cash_installments equals false
  definition above.single_deed_all_installments equals false
  assertion above.regional_bonus_amount = $0.00
  assertion above.net_tax = $100.00

  definition outside.current_tax_exact equals 100.0
  definition outside.state_deductions equals $0.00
  definition outside.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition outside.taxable_base equals $4,000.00
  definition outside.spontaneous_share equals 1.0
  definition outside.constitutive_public_document equals false
  definition outside.previous_non_formal_gifts equals $0.00
  definition outside.public_document_date equals Absent
  definition outside.delivery_date equals |2026-01-31|
  definition outside.simultaneous_delivery equals false
  definition outside.cash_or_article_12_assets equals false
  definition outside.source_of_funds_proven equals false
  definition outside.source_of_funds_declared equals false
  definition outside.cash_installments equals false
  definition outside.single_deed_all_installments equals false
  assertion outside.regional_bonus_amount = $99.00
  assertion outside.net_tax = $1.00

  definition anniversary.current_tax_exact equals 100.0
  definition anniversary.state_deductions equals $0.00
  definition anniversary.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition anniversary.taxable_base equals $4,000.00
  definition anniversary.spontaneous_share equals 1.0
  definition anniversary.constitutive_public_document equals false
  definition anniversary.previous_non_formal_gifts equals $1,100.00
  definition anniversary.public_document_date equals Absent
  definition anniversary.delivery_date equals |2026-01-31|
  definition anniversary.simultaneous_delivery equals false
  definition anniversary.cash_or_article_12_assets equals false
  definition anniversary.source_of_funds_proven equals false
  definition anniversary.source_of_funds_declared equals false
  definition anniversary.cash_installments equals false
  definition anniversary.single_deed_all_installments equals false
  assertion anniversary.regional_bonus_amount = $0.00
  assertion anniversary.net_tax = $100.00

  definition inside.current_tax_exact equals 100.0
  definition inside.state_deductions equals $0.00
  definition inside.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition inside.taxable_base equals $4,000.00
  definition inside.spontaneous_share equals 1.0
  definition inside.constitutive_public_document equals false
  definition inside.previous_non_formal_gifts equals $1,100.00
  definition inside.public_document_date equals Absent
  definition inside.delivery_date equals |2026-01-31|
  definition inside.simultaneous_delivery equals false
  definition inside.cash_or_article_12_assets equals false
  definition inside.source_of_funds_proven equals false
  definition inside.source_of_funds_declared equals false
  definition inside.cash_installments equals false
  definition inside.single_deed_all_installments equals false
  assertion inside.regional_bonus_amount = $0.00
  assertion inside.net_tax = $100.00

  definition prior_constitutive.current_tax_exact equals 100.0
  definition prior_constitutive.state_deductions equals $0.00
  definition prior_constitutive.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition prior_constitutive.taxable_base equals $4,000.00
  definition prior_constitutive.spontaneous_share equals 1.0
  definition prior_constitutive.constitutive_public_document equals false
  definition prior_constitutive.previous_non_formal_gifts equals $0.00
  definition prior_constitutive.public_document_date equals Absent
  definition prior_constitutive.delivery_date equals |2026-01-31|
  definition prior_constitutive.simultaneous_delivery equals false
  definition prior_constitutive.cash_or_article_12_assets equals false
  definition prior_constitutive.source_of_funds_proven equals false
  definition prior_constitutive.source_of_funds_declared equals false
  definition prior_constitutive.cash_installments equals false
  definition prior_constitutive.single_deed_all_installments equals false
  assertion prior_constitutive.regional_bonus_amount = $99.00
  assertion prior_constitutive.net_tax = $1.00

  definition cash_current_only.current_tax_exact equals 100.0
  definition cash_current_only.state_deductions equals $0.00
  definition cash_current_only.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cash_current_only.taxable_base equals $4,000.00
  definition cash_current_only.spontaneous_share equals 1.0
  definition cash_current_only.constitutive_public_document equals false
  definition cash_current_only.previous_non_formal_gifts equals $1,100.00
  definition cash_current_only.public_document_date equals Present content |2026-01-31|
  definition cash_current_only.delivery_date equals |2026-01-31|
  definition cash_current_only.simultaneous_delivery equals true
  definition cash_current_only.cash_or_article_12_assets equals true
  definition cash_current_only.source_of_funds_proven equals false
  definition cash_current_only.source_of_funds_declared equals false
  definition cash_current_only.cash_installments equals false
  definition cash_current_only.single_deed_all_installments equals false
  assertion cash_current_only.regional_bonus_amount = $99.00
  assertion cash_current_only.net_tax = $1.00
```

Para un título constitutivo no se añade la simultaneidad de la letra a). En una
entrega ordinaria de dinero, el mes de la letra b) no dispensa de simultaneidad.

```catala
#[test]
declaration scope Test_W8AN09_Form_Oracle:
  valid scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  not_simultaneous scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  constitutive scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  cash_late_delivery_proof scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Form_Oracle:
  definition valid.current_tax_exact equals 100.0
  definition valid.state_deductions equals $0.00
  definition valid.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition valid.taxable_base equals $6,000.00
  definition valid.spontaneous_share equals 1.0
  definition valid.constitutive_public_document equals false
  definition valid.previous_non_formal_gifts equals $0.00
  definition valid.public_document_date equals Present content |2026-01-31|
  definition valid.delivery_date equals |2026-01-31|
  definition valid.simultaneous_delivery equals true
  definition valid.cash_or_article_12_assets equals false
  definition valid.source_of_funds_proven equals false
  definition valid.source_of_funds_declared equals false
  definition valid.cash_installments equals false
  definition valid.single_deed_all_installments equals false
  assertion valid.regional_bonus_amount = $99.00
  assertion valid.net_tax = $1.00

  definition not_simultaneous.current_tax_exact equals 100.0
  definition not_simultaneous.state_deductions equals $0.00
  definition not_simultaneous.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition not_simultaneous.taxable_base equals $6,000.00
  definition not_simultaneous.spontaneous_share equals 1.0
  definition not_simultaneous.constitutive_public_document equals false
  definition not_simultaneous.previous_non_formal_gifts equals $0.00
  definition not_simultaneous.public_document_date equals Present content |2026-02-01|
  definition not_simultaneous.delivery_date equals |2026-01-31|
  definition not_simultaneous.simultaneous_delivery equals false
  definition not_simultaneous.cash_or_article_12_assets equals false
  definition not_simultaneous.source_of_funds_proven equals false
  definition not_simultaneous.source_of_funds_declared equals false
  definition not_simultaneous.cash_installments equals false
  definition not_simultaneous.single_deed_all_installments equals false
  assertion not_simultaneous.regional_bonus_amount = $0.00
  assertion not_simultaneous.net_tax = $100.00

  definition constitutive.current_tax_exact equals 100.0
  definition constitutive.state_deductions equals $0.00
  definition constitutive.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition constitutive.taxable_base equals $6,000.00
  definition constitutive.spontaneous_share equals 1.0
  definition constitutive.constitutive_public_document equals true
  definition constitutive.previous_non_formal_gifts equals $0.00
  definition constitutive.public_document_date equals Present content |2026-01-30|
  definition constitutive.delivery_date equals |2026-01-31|
  definition constitutive.simultaneous_delivery equals false
  definition constitutive.cash_or_article_12_assets equals false
  definition constitutive.source_of_funds_proven equals false
  definition constitutive.source_of_funds_declared equals false
  definition constitutive.cash_installments equals false
  definition constitutive.single_deed_all_installments equals false
  assertion constitutive.regional_bonus_amount = $99.00
  assertion constitutive.net_tax = $1.00

  definition cash_late_delivery_proof.current_tax_exact equals 100.0
  definition cash_late_delivery_proof.state_deductions equals $0.00
  definition cash_late_delivery_proof.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition cash_late_delivery_proof.taxable_base equals $6,000.00
  definition cash_late_delivery_proof.spontaneous_share equals 1.0
  definition cash_late_delivery_proof.constitutive_public_document equals false
  definition cash_late_delivery_proof.previous_non_formal_gifts equals $0.00
  definition cash_late_delivery_proof.public_document_date equals Present content |2026-02-01|
  definition cash_late_delivery_proof.delivery_date equals |2026-01-31|
  definition cash_late_delivery_proof.simultaneous_delivery equals false
  definition cash_late_delivery_proof.cash_or_article_12_assets equals true
  definition cash_late_delivery_proof.source_of_funds_proven equals true
  definition cash_late_delivery_proof.source_of_funds_declared equals true
  definition cash_late_delivery_proof.cash_installments equals false
  definition cash_late_delivery_proof.single_deed_all_installments equals false
  assertion cash_late_delivery_proof.regional_bonus_amount = $0.00
  assertion cash_late_delivery_proof.net_tax = $100.00
```

Metálico o activo del art. 12 IP. Se comprueban por separado justificación y manifestación.

```catala
#[test]
declaration scope Test_W8AN09_Funds_Oracle:
  neither scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  not_proven scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  not_declared scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  both scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Funds_Oracle:
  definition neither.current_tax_exact equals 100.0
  definition neither.state_deductions equals $0.00
  definition neither.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition neither.taxable_base equals $5,000.01
  definition neither.spontaneous_share equals 1.0
  definition neither.constitutive_public_document equals false
  definition neither.previous_non_formal_gifts equals $0.00
  definition neither.public_document_date equals Present content |2026-01-31|
  definition neither.delivery_date equals |2026-01-31|
  definition neither.simultaneous_delivery equals true
  definition neither.cash_or_article_12_assets equals true
  definition neither.source_of_funds_proven equals false
  definition neither.source_of_funds_declared equals false
  definition neither.cash_installments equals false
  definition neither.single_deed_all_installments equals false
  assertion neither.regional_bonus_amount = $0.00
  assertion neither.net_tax = $100.00

  definition not_proven.current_tax_exact equals 100.0
  definition not_proven.state_deductions equals $0.00
  definition not_proven.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition not_proven.taxable_base equals $5,000.01
  definition not_proven.spontaneous_share equals 1.0
  definition not_proven.constitutive_public_document equals false
  definition not_proven.previous_non_formal_gifts equals $0.00
  definition not_proven.public_document_date equals Present content |2026-01-31|
  definition not_proven.delivery_date equals |2026-01-31|
  definition not_proven.simultaneous_delivery equals true
  definition not_proven.cash_or_article_12_assets equals true
  definition not_proven.source_of_funds_proven equals false
  definition not_proven.source_of_funds_declared equals true
  definition not_proven.cash_installments equals false
  definition not_proven.single_deed_all_installments equals false
  assertion not_proven.regional_bonus_amount = $0.00
  assertion not_proven.net_tax = $100.00

  definition not_declared.current_tax_exact equals 100.0
  definition not_declared.state_deductions equals $0.00
  definition not_declared.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition not_declared.taxable_base equals $5,000.01
  definition not_declared.spontaneous_share equals 1.0
  definition not_declared.constitutive_public_document equals false
  definition not_declared.previous_non_formal_gifts equals $0.00
  definition not_declared.public_document_date equals Present content |2026-01-31|
  definition not_declared.delivery_date equals |2026-01-31|
  definition not_declared.simultaneous_delivery equals true
  definition not_declared.cash_or_article_12_assets equals true
  definition not_declared.source_of_funds_proven equals true
  definition not_declared.source_of_funds_declared equals false
  definition not_declared.cash_installments equals false
  definition not_declared.single_deed_all_installments equals false
  assertion not_declared.regional_bonus_amount = $0.00
  assertion not_declared.net_tax = $100.00

  definition both.current_tax_exact equals 100.0
  definition both.state_deductions equals $0.00
  definition both.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition both.taxable_base equals $5,000.01
  definition both.spontaneous_share equals 1.0
  definition both.constitutive_public_document equals false
  definition both.previous_non_formal_gifts equals $0.00
  definition both.public_document_date equals Present content |2026-01-31|
  definition both.delivery_date equals |2026-01-31|
  definition both.simultaneous_delivery equals true
  definition both.cash_or_article_12_assets equals true
  definition both.source_of_funds_proven equals true
  definition both.source_of_funds_declared equals true
  definition both.cash_installments equals false
  definition both.single_deed_all_installments equals false
  assertion both.regional_bonus_amount = $99.00
  assertion both.net_tax = $1.00
```

Primera entrega el 31 de enero de 2026. La escritura única de todas las entregas
puede otorgarse hasta el último día de febrero inclusive.

```catala
#[test]
declaration scope Test_W8AN09_Installments_Oracle:
  at_signature scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  before scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  deadline scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  late scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  separate_deeds scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus
  omitted scope Isd_andalucia_donation_bonus.IsdAndaluciaDonationBonus

scope Test_W8AN09_Installments_Oracle:
  definition at_signature.current_tax_exact equals 100.0
  definition at_signature.state_deductions equals $0.00
  definition at_signature.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition at_signature.taxable_base equals $6,000.00
  definition at_signature.spontaneous_share equals 1.0
  definition at_signature.constitutive_public_document equals false
  definition at_signature.previous_non_formal_gifts equals $0.00
  definition at_signature.public_document_date equals Present content |2026-01-31|
  definition at_signature.delivery_date equals |2026-01-31|
  definition at_signature.simultaneous_delivery equals true
  definition at_signature.cash_or_article_12_assets equals true
  definition at_signature.source_of_funds_proven equals true
  definition at_signature.source_of_funds_declared equals true
  definition at_signature.cash_installments equals true
  definition at_signature.single_deed_all_installments equals true
  assertion at_signature.regional_bonus_amount = $99.00
  assertion at_signature.net_tax = $1.00

  definition before.current_tax_exact equals 100.0
  definition before.state_deductions equals $0.00
  definition before.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition before.taxable_base equals $6,000.00
  definition before.spontaneous_share equals 1.0
  definition before.constitutive_public_document equals false
  definition before.previous_non_formal_gifts equals $0.00
  definition before.public_document_date equals Present content |2026-02-27|
  definition before.delivery_date equals |2026-01-31|
  definition before.simultaneous_delivery equals false
  definition before.cash_or_article_12_assets equals true
  definition before.source_of_funds_proven equals true
  definition before.source_of_funds_declared equals true
  definition before.cash_installments equals true
  definition before.single_deed_all_installments equals true
  assertion before.regional_bonus_amount = $99.00
  assertion before.net_tax = $1.00

  definition deadline.current_tax_exact equals 100.0
  definition deadline.state_deductions equals $0.00
  definition deadline.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition deadline.taxable_base equals $6,000.00
  definition deadline.spontaneous_share equals 1.0
  definition deadline.constitutive_public_document equals false
  definition deadline.previous_non_formal_gifts equals $0.00
  definition deadline.public_document_date equals Present content |2026-02-28|
  definition deadline.delivery_date equals |2026-01-31|
  definition deadline.simultaneous_delivery equals false
  definition deadline.cash_or_article_12_assets equals true
  definition deadline.source_of_funds_proven equals true
  definition deadline.source_of_funds_declared equals true
  definition deadline.cash_installments equals true
  definition deadline.single_deed_all_installments equals true
  assertion deadline.regional_bonus_amount = $99.00
  assertion deadline.net_tax = $1.00

  definition late.current_tax_exact equals 100.0
  definition late.state_deductions equals $0.00
  definition late.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition late.taxable_base equals $6,000.00
  definition late.spontaneous_share equals 1.0
  definition late.constitutive_public_document equals false
  definition late.previous_non_formal_gifts equals $0.00
  definition late.public_document_date equals Present content |2026-03-01|
  definition late.delivery_date equals |2026-01-31|
  definition late.simultaneous_delivery equals false
  definition late.cash_or_article_12_assets equals true
  definition late.source_of_funds_proven equals true
  definition late.source_of_funds_declared equals true
  definition late.cash_installments equals true
  definition late.single_deed_all_installments equals true
  assertion late.regional_bonus_amount = $0.00
  assertion late.net_tax = $100.00

  definition separate_deeds.current_tax_exact equals 100.0
  definition separate_deeds.state_deductions equals $0.00
  definition separate_deeds.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition separate_deeds.taxable_base equals $6,000.00
  definition separate_deeds.spontaneous_share equals 1.0
  definition separate_deeds.constitutive_public_document equals false
  definition separate_deeds.previous_non_formal_gifts equals $0.00
  definition separate_deeds.public_document_date equals Present content |2026-01-31|
  definition separate_deeds.delivery_date equals |2026-01-31|
  definition separate_deeds.simultaneous_delivery equals true
  definition separate_deeds.cash_or_article_12_assets equals true
  definition separate_deeds.source_of_funds_proven equals true
  definition separate_deeds.source_of_funds_declared equals true
  definition separate_deeds.cash_installments equals true
  definition separate_deeds.single_deed_all_installments equals false
  assertion separate_deeds.regional_bonus_amount = $0.00
  assertion separate_deeds.net_tax = $100.00

  definition omitted.current_tax_exact equals 100.0
  definition omitted.state_deductions equals $0.00
  definition omitted.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition omitted.taxable_base equals $6,000.00
  definition omitted.spontaneous_share equals 1.0
  definition omitted.constitutive_public_document equals false
  definition omitted.previous_non_formal_gifts equals $0.00
  definition omitted.public_document_date equals Absent
  definition omitted.delivery_date equals |2026-01-31|
  definition omitted.simultaneous_delivery equals false
  definition omitted.cash_or_article_12_assets equals true
  definition omitted.source_of_funds_proven equals true
  definition omitted.source_of_funds_declared equals true
  definition omitted.cash_installments equals true
  definition omitted.single_deed_all_installments equals false
  assertion omitted.regional_bonus_amount = $0.00
  assertion omitted.net_tax = $100.00
```
