> Using Isd_andalucia_donation_startup
> Using Isd_state_tariff_and_tax

# W8-AN-05 · Oracle · Donaciones · constitución o ampliación

Ley 5/2021, art. 34 y ADR 083 §3. Se aísla el límite individual de reducción
del límite de base conjunta en entregas de varios donantes.

El 99 % de 1.010.101,01 € es 999.999,9999 €. Al céntimo alcanza el máximo individual.

```catala
#[test]
declaration scope Test_W8AN05_Single_Oracle:
  zero scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  cent scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  rate_below scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  rate_at scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  rate_above scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  below scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  million scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  above scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  before_cap scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  at_cap scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  past_cap scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  large scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Single_Oracle:
  definition zero.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition zero.donation_amount equals $0.00
  definition zero.multiple_gifts equals false
  definition zero.previous_donations_to_same_donee_amount equals $0.00
  definition zero.previous_reduction equals $0.00
  definition zero.fully_applied equals true
  definition zero.local_management_kept equals true
  definition zero.non_passive_business equals true
  definition zero.exclusive_purpose_in_public_document equals true
  definition zero.deed_date equals |2026-03-31|
  definition zero.investment_date equals |2026-09-30|
  assertion zero.startup_reduction = $0.00

  definition cent.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition cent.donation_amount equals $0.01
  definition cent.multiple_gifts equals false
  definition cent.previous_donations_to_same_donee_amount equals $0.00
  definition cent.previous_reduction equals $0.00
  definition cent.fully_applied equals true
  definition cent.local_management_kept equals true
  definition cent.non_passive_business equals true
  definition cent.exclusive_purpose_in_public_document equals true
  definition cent.deed_date equals |2026-03-31|
  definition cent.investment_date equals |2026-09-30|
  assertion cent.startup_reduction = $0.01

  definition rate_below.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition rate_below.donation_amount equals $99.99
  definition rate_below.multiple_gifts equals false
  definition rate_below.previous_donations_to_same_donee_amount equals $0.00
  definition rate_below.previous_reduction equals $0.00
  definition rate_below.fully_applied equals true
  definition rate_below.local_management_kept equals true
  definition rate_below.non_passive_business equals true
  definition rate_below.exclusive_purpose_in_public_document equals true
  definition rate_below.deed_date equals |2026-03-31|
  definition rate_below.investment_date equals |2026-09-30|
  assertion rate_below.startup_reduction = $98.99

  definition rate_at.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition rate_at.donation_amount equals $100.00
  definition rate_at.multiple_gifts equals false
  definition rate_at.previous_donations_to_same_donee_amount equals $0.00
  definition rate_at.previous_reduction equals $0.00
  definition rate_at.fully_applied equals true
  definition rate_at.local_management_kept equals true
  definition rate_at.non_passive_business equals true
  definition rate_at.exclusive_purpose_in_public_document equals true
  definition rate_at.deed_date equals |2026-03-31|
  definition rate_at.investment_date equals |2026-09-30|
  assertion rate_at.startup_reduction = $99.00

  definition rate_above.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition rate_above.donation_amount equals $100.01
  definition rate_above.multiple_gifts equals false
  definition rate_above.previous_donations_to_same_donee_amount equals $0.00
  definition rate_above.previous_reduction equals $0.00
  definition rate_above.fully_applied equals true
  definition rate_above.local_management_kept equals true
  definition rate_above.non_passive_business equals true
  definition rate_above.exclusive_purpose_in_public_document equals true
  definition rate_above.deed_date equals |2026-03-31|
  definition rate_above.investment_date equals |2026-09-30|
  assertion rate_above.startup_reduction = $99.01

  definition below.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition below.donation_amount equals $999,999.99
  definition below.multiple_gifts equals false
  definition below.previous_donations_to_same_donee_amount equals $0.00
  definition below.previous_reduction equals $0.00
  definition below.fully_applied equals true
  definition below.local_management_kept equals true
  definition below.non_passive_business equals true
  definition below.exclusive_purpose_in_public_document equals true
  definition below.deed_date equals |2026-03-31|
  definition below.investment_date equals |2026-09-30|
  assertion below.startup_reduction = $989,999.99

  definition million.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition million.donation_amount equals $1,000,000.00
  definition million.multiple_gifts equals false
  definition million.previous_donations_to_same_donee_amount equals $0.00
  definition million.previous_reduction equals $0.00
  definition million.fully_applied equals true
  definition million.local_management_kept equals true
  definition million.non_passive_business equals true
  definition million.exclusive_purpose_in_public_document equals true
  definition million.deed_date equals |2026-03-31|
  definition million.investment_date equals |2026-09-30|
  assertion million.startup_reduction = $990,000.00

  definition above.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition above.donation_amount equals $1,000,000.01
  definition above.multiple_gifts equals false
  definition above.previous_donations_to_same_donee_amount equals $0.00
  definition above.previous_reduction equals $0.00
  definition above.fully_applied equals true
  definition above.local_management_kept equals true
  definition above.non_passive_business equals true
  definition above.exclusive_purpose_in_public_document equals true
  definition above.deed_date equals |2026-03-31|
  definition above.investment_date equals |2026-09-30|
  assertion above.startup_reduction = $990,000.01

  definition before_cap.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition before_cap.donation_amount equals $1,010,101.00
  definition before_cap.multiple_gifts equals false
  definition before_cap.previous_donations_to_same_donee_amount equals $0.00
  definition before_cap.previous_reduction equals $0.00
  definition before_cap.fully_applied equals true
  definition before_cap.local_management_kept equals true
  definition before_cap.non_passive_business equals true
  definition before_cap.exclusive_purpose_in_public_document equals true
  definition before_cap.deed_date equals |2026-03-31|
  definition before_cap.investment_date equals |2026-09-30|
  assertion before_cap.startup_reduction = $999,999.99

  definition at_cap.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition at_cap.donation_amount equals $1,010,101.01
  definition at_cap.multiple_gifts equals false
  definition at_cap.previous_donations_to_same_donee_amount equals $0.00
  definition at_cap.previous_reduction equals $0.00
  definition at_cap.fully_applied equals true
  definition at_cap.local_management_kept equals true
  definition at_cap.non_passive_business equals true
  definition at_cap.exclusive_purpose_in_public_document equals true
  definition at_cap.deed_date equals |2026-03-31|
  definition at_cap.investment_date equals |2026-09-30|
  assertion at_cap.startup_reduction = $1,000,000.00

  definition past_cap.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition past_cap.donation_amount equals $1,010,101.02
  definition past_cap.multiple_gifts equals false
  definition past_cap.previous_donations_to_same_donee_amount equals $0.00
  definition past_cap.previous_reduction equals $0.00
  definition past_cap.fully_applied equals true
  definition past_cap.local_management_kept equals true
  definition past_cap.non_passive_business equals true
  definition past_cap.exclusive_purpose_in_public_document equals true
  definition past_cap.deed_date equals |2026-03-31|
  definition past_cap.investment_date equals |2026-09-30|
  assertion past_cap.startup_reduction = $1,000,000.00

  definition large.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition large.donation_amount equals $2,000,000.00
  definition large.multiple_gifts equals false
  definition large.previous_donations_to_same_donee_amount equals $0.00
  definition large.previous_reduction equals $0.00
  definition large.fully_applied equals true
  definition large.local_management_kept equals true
  definition large.non_passive_business equals true
  definition large.exclusive_purpose_in_public_document equals true
  definition large.deed_date equals |2026-03-31|
  definition large.investment_date equals |2026-09-30|
  assertion large.startup_reduction = $1,000,000.00
```

Tras 900.000 € se restan 891.000 € ya disfrutados. Si la primera entrega sola
agotó el millón de reducción, el saldo de la nueva entrega queda en cero.

```catala
#[test]
declaration scope Test_W8AN05_Multiple_Oracle:
  below scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  equal scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  above scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  exhausted scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  negative_balance scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  one_cent_left scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Multiple_Oracle:
  definition below.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition below.donation_amount equals $99,999.99
  definition below.multiple_gifts equals true
  definition below.previous_donations_to_same_donee_amount equals $900,000.00
  definition below.previous_reduction equals $891,000.00
  definition below.fully_applied equals true
  definition below.local_management_kept equals true
  definition below.non_passive_business equals true
  definition below.exclusive_purpose_in_public_document equals true
  definition below.deed_date equals |2026-03-31|
  definition below.investment_date equals |2026-09-30|
  assertion below.startup_reduction = $98,999.99

  definition equal.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition equal.donation_amount equals $100,000.00
  definition equal.multiple_gifts equals true
  definition equal.previous_donations_to_same_donee_amount equals $900,000.00
  definition equal.previous_reduction equals $891,000.00
  definition equal.fully_applied equals true
  definition equal.local_management_kept equals true
  definition equal.non_passive_business equals true
  definition equal.exclusive_purpose_in_public_document equals true
  definition equal.deed_date equals |2026-03-31|
  definition equal.investment_date equals |2026-09-30|
  assertion equal.startup_reduction = $99,000.00

  definition above.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition above.donation_amount equals $100,000.01
  definition above.multiple_gifts equals true
  definition above.previous_donations_to_same_donee_amount equals $900,000.00
  definition above.previous_reduction equals $891,000.00
  definition above.fully_applied equals true
  definition above.local_management_kept equals true
  definition above.non_passive_business equals true
  definition above.exclusive_purpose_in_public_document equals true
  definition above.deed_date equals |2026-03-31|
  definition above.investment_date equals |2026-09-30|
  assertion above.startup_reduction = $99,000.00

  definition exhausted.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition exhausted.donation_amount equals $10,000.00
  definition exhausted.multiple_gifts equals true
  definition exhausted.previous_donations_to_same_donee_amount equals $1,000,000.00
  definition exhausted.previous_reduction equals $990,000.00
  definition exhausted.fully_applied equals true
  definition exhausted.local_management_kept equals true
  definition exhausted.non_passive_business equals true
  definition exhausted.exclusive_purpose_in_public_document equals true
  definition exhausted.deed_date equals |2026-03-31|
  definition exhausted.investment_date equals |2026-09-30|
  assertion exhausted.startup_reduction = $0.00

  definition negative_balance.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition negative_balance.donation_amount equals $10,000.00
  definition negative_balance.multiple_gifts equals true
  definition negative_balance.previous_donations_to_same_donee_amount equals $1,010,101.01
  definition negative_balance.previous_reduction equals $1,000,000.00
  definition negative_balance.fully_applied equals true
  definition negative_balance.local_management_kept equals true
  definition negative_balance.non_passive_business equals true
  definition negative_balance.exclusive_purpose_in_public_document equals true
  definition negative_balance.deed_date equals |2026-03-31|
  definition negative_balance.investment_date equals |2026-09-30|
  assertion negative_balance.startup_reduction = $0.00

  definition one_cent_left.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition one_cent_left.donation_amount equals $10,000.00
  definition one_cent_left.multiple_gifts equals true
  definition one_cent_left.previous_donations_to_same_donee_amount equals $999,999.99
  definition one_cent_left.previous_reduction equals ($990,000.00 + (-$0.01))
  definition one_cent_left.fully_applied equals true
  definition one_cent_left.local_management_kept equals true
  definition one_cent_left.non_passive_business equals true
  definition one_cent_left.exclusive_purpose_in_public_document equals true
  definition one_cent_left.deed_date equals |2026-03-31|
  definition one_cent_left.investment_date equals |2026-09-30|
  assertion one_cent_left.startup_reduction = $0.01
```

Escritura el 31 de marzo. El sexto mes termina el 30 de septiembre.

```catala
#[test]
declaration scope Test_W8AN05_Investment_Oracle:
  immediate scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  before scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  deadline scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  late scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Investment_Oracle:
  definition immediate.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition immediate.donation_amount equals $10,000.00
  definition immediate.multiple_gifts equals false
  definition immediate.previous_donations_to_same_donee_amount equals $0.00
  definition immediate.previous_reduction equals $0.00
  definition immediate.fully_applied equals true
  definition immediate.local_management_kept equals true
  definition immediate.non_passive_business equals true
  definition immediate.exclusive_purpose_in_public_document equals true
  definition immediate.deed_date equals |2026-03-31|
  definition immediate.investment_date equals |2026-03-31|
  assertion immediate.startup_reduction = $9,900.00

  definition before.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition before.donation_amount equals $10,000.00
  definition before.multiple_gifts equals false
  definition before.previous_donations_to_same_donee_amount equals $0.00
  definition before.previous_reduction equals $0.00
  definition before.fully_applied equals true
  definition before.local_management_kept equals true
  definition before.non_passive_business equals true
  definition before.exclusive_purpose_in_public_document equals true
  definition before.deed_date equals |2026-03-31|
  definition before.investment_date equals |2026-09-29|
  assertion before.startup_reduction = $9,900.00

  definition deadline.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition deadline.donation_amount equals $10,000.00
  definition deadline.multiple_gifts equals false
  definition deadline.previous_donations_to_same_donee_amount equals $0.00
  definition deadline.previous_reduction equals $0.00
  definition deadline.fully_applied equals true
  definition deadline.local_management_kept equals true
  definition deadline.non_passive_business equals true
  definition deadline.exclusive_purpose_in_public_document equals true
  definition deadline.deed_date equals |2026-03-31|
  definition deadline.investment_date equals |2026-09-30|
  assertion deadline.startup_reduction = $9,900.00

  definition late.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition late.donation_amount equals $10,000.00
  definition late.multiple_gifts equals false
  definition late.previous_donations_to_same_donee_amount equals $0.00
  definition late.previous_reduction equals $0.00
  definition late.fully_applied equals true
  definition late.local_management_kept equals true
  definition late.non_passive_business equals true
  definition late.exclusive_purpose_in_public_document equals true
  definition late.deed_date equals |2026-03-31|
  definition late.investment_date equals |2026-10-01|
  assertion late.startup_reduction = $0.00
```

Gestión y dirección acreditadas a los cero, dos, tres y cuatro años y dispensa por muerte.

```catala
#[test]
declaration scope Test_W8AN05_Conditions_Oracle:
  first scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  second scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  fourth scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  partial scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  passive scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  missing_clause scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  immediate_move scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  year_2 scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  year_3 scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  year_4 scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift
  early_death scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Conditions_Oracle:
  definition first.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition first.donation_amount equals $10,000.00
  definition first.multiple_gifts equals false
  definition first.previous_donations_to_same_donee_amount equals $0.00
  definition first.previous_reduction equals $0.00
  definition first.fully_applied equals true
  definition first.local_management_kept equals true
  definition first.non_passive_business equals true
  definition first.exclusive_purpose_in_public_document equals true
  definition first.deed_date equals |2026-03-31|
  definition first.investment_date equals |2026-09-30|
  assertion first.startup_reduction = $9,900.00

  definition second.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition second.donation_amount equals $10,000.00
  definition second.multiple_gifts equals false
  definition second.previous_donations_to_same_donee_amount equals $0.00
  definition second.previous_reduction equals $0.00
  definition second.fully_applied equals true
  definition second.local_management_kept equals true
  definition second.non_passive_business equals true
  definition second.exclusive_purpose_in_public_document equals true
  definition second.deed_date equals |2026-03-31|
  definition second.investment_date equals |2026-09-30|
  assertion second.startup_reduction = $9,900.00

  definition fourth.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition fourth.donation_amount equals $10,000.00
  definition fourth.multiple_gifts equals false
  definition fourth.previous_donations_to_same_donee_amount equals $0.00
  definition fourth.previous_reduction equals $0.00
  definition fourth.fully_applied equals true
  definition fourth.local_management_kept equals true
  definition fourth.non_passive_business equals true
  definition fourth.exclusive_purpose_in_public_document equals true
  definition fourth.deed_date equals |2026-03-31|
  definition fourth.investment_date equals |2026-09-30|
  assertion fourth.startup_reduction = $0.00

  definition partial.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition partial.donation_amount equals $10,000.00
  definition partial.multiple_gifts equals false
  definition partial.previous_donations_to_same_donee_amount equals $0.00
  definition partial.previous_reduction equals $0.00
  definition partial.fully_applied equals false
  definition partial.local_management_kept equals true
  definition partial.non_passive_business equals true
  definition partial.exclusive_purpose_in_public_document equals true
  definition partial.deed_date equals |2026-03-31|
  definition partial.investment_date equals |2026-09-30|
  assertion partial.startup_reduction = $0.00

  definition passive.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition passive.donation_amount equals $10,000.00
  definition passive.multiple_gifts equals false
  definition passive.previous_donations_to_same_donee_amount equals $0.00
  definition passive.previous_reduction equals $0.00
  definition passive.fully_applied equals true
  definition passive.local_management_kept equals true
  definition passive.non_passive_business equals false
  definition passive.exclusive_purpose_in_public_document equals true
  definition passive.deed_date equals |2026-03-31|
  definition passive.investment_date equals |2026-09-30|
  assertion passive.startup_reduction = $0.00

  definition missing_clause.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition missing_clause.donation_amount equals $10,000.00
  definition missing_clause.multiple_gifts equals false
  definition missing_clause.previous_donations_to_same_donee_amount equals $0.00
  definition missing_clause.previous_reduction equals $0.00
  definition missing_clause.fully_applied equals true
  definition missing_clause.local_management_kept equals true
  definition missing_clause.non_passive_business equals true
  definition missing_clause.exclusive_purpose_in_public_document equals false
  definition missing_clause.deed_date equals |2026-03-31|
  definition missing_clause.investment_date equals |2026-09-30|
  assertion missing_clause.startup_reduction = $0.00

  definition immediate_move.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition immediate_move.donation_amount equals $10,000.00
  definition immediate_move.multiple_gifts equals false
  definition immediate_move.previous_donations_to_same_donee_amount equals $0.00
  definition immediate_move.previous_reduction equals $0.00
  definition immediate_move.fully_applied equals true
  definition immediate_move.local_management_kept equals false
  definition immediate_move.non_passive_business equals true
  definition immediate_move.exclusive_purpose_in_public_document equals true
  definition immediate_move.deed_date equals |2026-03-31|
  definition immediate_move.investment_date equals |2026-09-30|
  assertion immediate_move.startup_reduction = $0.00

  definition year_2.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition year_2.donation_amount equals $10,000.00
  definition year_2.multiple_gifts equals false
  definition year_2.previous_donations_to_same_donee_amount equals $0.00
  definition year_2.previous_reduction equals $0.00
  definition year_2.fully_applied equals true
  definition year_2.local_management_kept equals false
  definition year_2.non_passive_business equals true
  definition year_2.exclusive_purpose_in_public_document equals true
  definition year_2.deed_date equals |2026-03-31|
  definition year_2.investment_date equals |2026-09-30|
  assertion year_2.startup_reduction = $0.00

  definition year_3.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition year_3.donation_amount equals $10,000.00
  definition year_3.multiple_gifts equals false
  definition year_3.previous_donations_to_same_donee_amount equals $0.00
  definition year_3.previous_reduction equals $0.00
  definition year_3.fully_applied equals true
  definition year_3.local_management_kept equals true
  definition year_3.non_passive_business equals true
  definition year_3.exclusive_purpose_in_public_document equals true
  definition year_3.deed_date equals |2026-03-31|
  definition year_3.investment_date equals |2026-09-30|
  assertion year_3.startup_reduction = $9,900.00

  definition year_4.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition year_4.donation_amount equals $10,000.00
  definition year_4.multiple_gifts equals false
  definition year_4.previous_donations_to_same_donee_amount equals $0.00
  definition year_4.previous_reduction equals $0.00
  definition year_4.fully_applied equals true
  definition year_4.local_management_kept equals true
  definition year_4.non_passive_business equals true
  definition year_4.exclusive_purpose_in_public_document equals true
  definition year_4.deed_date equals |2026-03-31|
  definition year_4.investment_date equals |2026-09-30|
  assertion year_4.startup_reduction = $9,900.00

  definition early_death.donor_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition early_death.donation_amount equals $10,000.00
  definition early_death.multiple_gifts equals false
  definition early_death.previous_donations_to_same_donee_amount equals $0.00
  definition early_death.previous_reduction equals $0.00
  definition early_death.fully_applied equals true
  definition early_death.local_management_kept equals true
  definition early_death.non_passive_business equals true
  definition early_death.exclusive_purpose_in_public_document equals true
  definition early_death.deed_date equals |2026-03-31|
  definition early_death.investment_date equals |2026-09-30|
  assertion early_death.startup_reduction = $9,900.00
```
