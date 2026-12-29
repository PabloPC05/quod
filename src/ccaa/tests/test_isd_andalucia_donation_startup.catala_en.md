> Using Isd_andalucia_donation_startup
> Using Isd_state_tariff_and_tax

# W8-AN-05 · Pruebas del Coder

Las fronteras de hechos ya acreditados se representan con los datos que
recibe el módulo según el ADR 083.

```catala
#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Base0At:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Base0At:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $0.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Base0Above:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Base0Above:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $0.01
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.01

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Base1000000Below:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Base1000000Below:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $999,999.99
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $989,999.99

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Base1000000At:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Base1000000At:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $1,000,000.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $990,000.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Base1000000Above:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Base1000000Above:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $1,000,000.01
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $990,000.01

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_CutBelow:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_CutBelow:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $1,010,101.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $999,999.99

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_CutAt:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_CutAt:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $1,010,101.01
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $1,000,000.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_CutAbove:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_CutAbove:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $1,010,101.02
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $1,000,000.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_GroupI:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_GroupI:
  definition result.donor_group equals GroupI
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_GroupII:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_GroupII:
  definition result.donor_group equals GroupII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_GroupIII:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_GroupIII:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_GroupIV:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_GroupIV:
  definition result.donor_group equals GroupIV
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_InvestmentBefore:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_InvestmentBefore:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2026-08-30|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_InvestmentSame:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_InvestmentSame:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2026-08-31|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_InvestmentEve:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_InvestmentEve:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-27|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_InvestmentLimit:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_InvestmentLimit:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_InvestmentLate:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_InvestmentLate:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-03-01|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_LocalYears0:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_LocalYears0:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals 0 >= 3
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_LocalYears2:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_LocalYears2:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals 2 >= 3
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_LocalYears3:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_LocalYears3:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals 3 >= 3
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_LocalYears4:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_LocalYears4:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals 4 >= 3
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Missing_fully_applied:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Missing_fully_applied:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals false
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Missing_non_passive_business:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Missing_non_passive_business:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals false
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_Missing_exclusive_purpose_in_public_document:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_Missing_exclusive_purpose_in_public_document:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals false
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_AggregateBelow:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_AggregateBelow:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $99.99
  definition result.multiple_gifts equals true
  definition result.previous_donations_to_same_donee_amount equals $999,900.00
  definition result.previous_reduction equals $989,901.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $98.99

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_AggregateAt:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_AggregateAt:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals true
  definition result.previous_donations_to_same_donee_amount equals $999,900.00
  definition result.previous_reduction equals $989,901.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_AggregateAbove:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_AggregateAbove:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.01
  definition result.multiple_gifts equals true
  definition result.previous_donations_to_same_donee_amount equals $999,900.00
  definition result.previous_reduction equals $989,901.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $99.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_NoRecovery:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_NoRecovery:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals true
  definition result.previous_donations_to_same_donee_amount equals $1,010,101.02
  definition result.previous_reduction equals $1,000,000.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
  assertion result.startup_reduction = $0.00

#[test]
declaration scope Test_W8AN05_Coder_StartupGift_AggregateLate:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Test_W8AN05_Coder_StartupGift_AggregateLate:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals true
  definition result.previous_donations_to_same_donee_amount equals $100.00
  definition result.previous_reduction equals $99.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-03-01|
  assertion result.startup_reduction = $0.00
```

## Rechazos del contrato

Ejecutar cada caso con `catala interpret --whole-program -s Reject_…`.
Cada llamada debe fallar por una aserción del módulo.

```catala
declaration scope Reject_W8AN05_Coder_StartupGift_Base0Below:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Reject_W8AN05_Coder_StartupGift_Base0Below:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals -$0.01
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals $0.00
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|

declaration scope Reject_W8AN05_Coder_StartupGift_NegativePrior:
  output result scope Isd_andalucia_donation_startup.IsdAndaluciaStartupGift

scope Reject_W8AN05_Coder_StartupGift_NegativePrior:
  definition result.donor_group equals GroupIII
  definition result.donation_amount equals $100.00
  definition result.multiple_gifts equals false
  definition result.previous_donations_to_same_donee_amount equals $0.00
  definition result.previous_reduction equals -$0.01
  definition result.fully_applied equals true
  definition result.local_management_kept equals true
  definition result.non_passive_business equals true
  definition result.exclusive_purpose_in_public_document equals true
  definition result.deed_date equals |2026-08-31|
  definition result.investment_date equals |2027-02-28|
```
