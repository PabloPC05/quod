> Using Isd_andalucia_donation_home
> Using Fiscal_types

# W8-AN-04 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base0At:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base0At:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base0Above:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base0Above:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.01

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base150000Below:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base150000Below:
  definition result.donation_amount equals $149,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $148,499.99

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base150000At:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base150000At:
  definition result.donation_amount equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $148,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base150000Above:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base150000Above:
  definition result.donation_amount equals $150,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $148,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base250000Below:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base250000Below:
  definition result.donation_amount equals $249,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $247,499.99

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base250000At:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base250000At:
  definition result.donation_amount equals $250,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $247,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Base250000Above:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Base250000Above:
  definition result.donation_amount equals $250,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $247,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_WealthZero:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_WealthZero:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $0.00
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_WealthBelow:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_WealthBelow:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.10
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_WealthAt:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_WealthAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_WealthAbove:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_WealthAbove:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.12
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Age0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Age0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Age34:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Age34:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Age35:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Age35:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Age36:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Age36:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability0:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 0 >= 65 then AtLeast65 else if 0 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability32:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability32:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 32 >= 65 then AtLeast65 else if 32 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability33:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability33:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 33 >= 65 then AtLeast65 else if 33 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability34:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability34:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 34 >= 65 then AtLeast65 else if 34 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability64:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability64:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 64 >= 65 then AtLeast65 else if 64 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability65:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability65:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 65 >= 65 then AtLeast65 else if 65 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Disability66:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Disability66:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 66 >= 65 then AtLeast65 else if 66 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Judgment0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Judgment0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 0 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Judgment9:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Judgment9:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 9 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Judgment10:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Judgment10:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 10 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Judgment11:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Judgment11:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 11 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Retention0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Retention0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 0 >= 3
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Retention2:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Retention2:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 2 >= 3
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Retention3:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Retention3:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 3 >= 3
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Retention4:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Retention4:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 4 >= 3
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Terrorism:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Terrorism:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals true
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_ConcurrentGrounds:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_ConcurrentGrounds:
  definition result.donation_amount equals $300,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.domestic_violence_victim equals true
  definition result.terrorism_victim_or_affected equals true
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $247,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Remaining:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Remaining:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $149,999.99
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.01

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Exhausted:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Exhausted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $150,000.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Excess:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Excess:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $150,000.01
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_DisabilityRemaining:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_DisabilityRemaining:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $249,950.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $49.50

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Unrelated:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Unrelated:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals false
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base0At:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base0At:
  definition result.donation_amount equals $0.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base0Above:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base0Above:
  definition result.donation_amount equals $0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.01

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base150000Below:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base150000Below:
  definition result.donation_amount equals $149,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $148,499.99

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base150000At:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base150000At:
  definition result.donation_amount equals $150,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $148,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base150000Above:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base150000Above:
  definition result.donation_amount equals $150,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $148,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base250000Below:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base250000Below:
  definition result.donation_amount equals $249,999.99
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $247,499.99

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base250000At:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base250000At:
  definition result.donation_amount equals $250,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $247,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Base250000Above:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Base250000Above:
  definition result.donation_amount equals $250,000.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $247,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_WealthZero:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_WealthZero:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $0.00
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_WealthBelow:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_WealthBelow:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.10
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_WealthAt:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_WealthAt:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_WealthAbove:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_WealthAbove:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.12
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Age0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Age0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 0
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Age34:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Age34:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Age35:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Age35:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Age36:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Age36:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability0:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 0 >= 65 then AtLeast65 else if 0 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability32:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability32:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 32 >= 65 then AtLeast65 else if 32 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability33:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability33:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 33 >= 65 then AtLeast65 else if 33 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability34:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability34:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 34 >= 65 then AtLeast65 else if 34 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability64:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability64:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 64 >= 65 then AtLeast65 else if 64 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability65:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability65:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 65 >= 65 then AtLeast65 else if 65 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Disability66:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Disability66:
  definition result.donation_amount equals $200,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals if 66 >= 65 then AtLeast65 else if 66 >= 33 then Between33And65 else None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $198,000.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Judgment0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Judgment0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 0 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Judgment9:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Judgment9:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 9 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Judgment10:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Judgment10:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 10 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Judgment11:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Judgment11:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 35
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals 11 <= 10
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Retention0:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Retention0:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 0 >= 3
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Retention2:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Retention2:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 2 >= 3
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Retention3:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Retention3:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 3 >= 3
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Retention4:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Retention4:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals 4 >= 3
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Terrorism:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Terrorism:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 36
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals true
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_ConcurrentGrounds:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_ConcurrentGrounds:
  definition result.donation_amount equals $300,000.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals AtLeast65
  definition result.domestic_violence_victim equals true
  definition result.terrorism_victim_or_affected equals true
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $247,500.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Remaining:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Remaining:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $149,999.99
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.01

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Exhausted:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Exhausted:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $150,000.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Excess:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Excess:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $150,000.01
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_DisabilityRemaining:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_DisabilityRemaining:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $249,950.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals Between33And65
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $49.50

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_Unrelated:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_Unrelated:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals false
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_PurchaseBefore:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_PurchaseBefore:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-01-30|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_PurchaseSame:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_PurchaseSame:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-01-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_PurchaseEve:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_PurchaseEve:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-30|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_PurchaseLimit:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_PurchaseLimit:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_PurchaseLate:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_PurchaseLate:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-04-01|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_ExtendedDeadline:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_ExtendedDeadline:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-04-02|
  definition result.filing_deadline equals |2026-04-02|
  assertion result.home_cash_reduction = $99.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Partial:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Partial:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals false
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_Outside:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_Outside:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals false
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeCash_MissingDeed:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Test_W8AN04_Coder_HomeCash_MissingDeed:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals false
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|
  assertion result.home_cash_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_BareOwnership:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_BareOwnership:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals false
  definition result.habitual_use_and_retention_in_deed equals true
  assertion result.home_donation_reduction = $0.00

#[test]
declaration scope Test_W8AN04_Coder_HomeGift_MissingCommitment:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Test_W8AN04_Coder_HomeGift_MissingCommitment:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals false
  assertion result.home_donation_reduction = $0.00
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN04_Coder_HomeCash_Base0Below:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Reject_W8AN04_Coder_HomeCash_Base0Below:
  definition result.donation_amount equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|

declaration scope Reject_W8AN04_Coder_HomeCash_NegativePrior:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeCash

scope Reject_W8AN04_Coder_HomeCash_NegativePrior:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals -$0.01
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.fully_applied equals true
  definition result.home_in_andalusia equals true
  definition result.purchase_deed_records_donation equals true
  definition result.donation_date equals |2026-01-31|
  definition result.home_acquisition_date equals |2026-03-31|
  definition result.filing_deadline equals |2026-03-31|

declaration scope Reject_W8AN04_Coder_HomeGift_Base0Below:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Reject_W8AN04_Coder_HomeGift_Base0Below:
  definition result.donation_amount equals -$0.01
  definition result.previous_reduction_base equals $0.00
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true

declaration scope Reject_W8AN04_Coder_HomeGift_NegativePrior:
  output result scope Isd_andalucia_donation_home.IsdAndaluciaHomeGift

scope Reject_W8AN04_Coder_HomeGift_NegativePrior:
  definition result.donation_amount equals $100.00
  definition result.previous_reduction_base equals -$0.01
  definition result.from_ascendant equals true
  definition result.donee_completed_age equals 34
  definition result.taxpayer_disability_level equals None
  definition result.domestic_violence_victim equals false
  definition result.terrorism_victim_or_affected equals false
  definition result.preexisting_wealth equals $402,678.11
  definition result.habitual_home_kept_three_years equals true
  definition result.full_ownership equals true
  definition result.habitual_use_and_retention_in_deed equals true
```
