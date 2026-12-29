> Using Isd_illes_balears_donation_startup

# W8-IB-19 · ISD 2026 · Illes Balears · Donaciones · constitución de empresas

Arts. 45, 45 bis y 45 ter. La mitad de 199.999,99 € son 99.999,995 €. El 70 % de 299.999,99 € son 209.999,993 €. Los dieciocho meses desde el 31 de agosto de 2026 vencen el 29 de febrero de 2028.

Los cuatro años y el parentesco hasta tercer grado se prueban mediante los indicadores del expediente. El plazo de un mes de la complementaria carece de entradas y salidas. Como control documental, para un incumplimiento el 2 de noviembre de 2026, ese día y el 1 y 2 de diciembre están en plazo. El 3 de diciembre queda fuera.

```catala
#[test]
declaration scope Test_IB19_GeneralNegative_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_GeneralNegative_Oracle:
  definition result.investment_value equals -$0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_GeneralZero_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_GeneralZero_Oracle:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_GeneralCent_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_GeneralCent_Oracle:
  definition result.investment_value equals $0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.005
```

```catala
#[test]
declaration scope Test_IB19_GeneralBelow_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_GeneralBelow_Oracle:
  definition result.investment_value equals $199,999.99
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 99999.995
```

```catala
#[test]
declaration scope Test_IB19_GeneralAt_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_GeneralAt_Oracle:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB19_GeneralAbove_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_GeneralAbove_Oracle:
  definition result.investment_value equals $200,000.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_IB19_CulturalZero_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_CulturalZero_Oracle:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_CulturalBelow_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_CulturalBelow_Oracle:
  definition result.investment_value equals $299,999.99
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $209,999.99
  assertion result.startup_reduction_exact = 209999.993
```

```catala
#[test]
declaration scope Test_IB19_CulturalAt_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_CulturalAt_Oracle:
  definition result.investment_value equals $300,000.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $210,000.00
  assertion result.startup_reduction_exact = 210000.0
```

```catala
#[test]
declaration scope Test_IB19_CulturalAbove_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_CulturalAbove_Oracle:
  definition result.investment_value equals $300,000.01
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $210,000.00
  assertion result.startup_reduction_exact = 210000.0
```

```catala
#[test]
declaration scope Test_IB19_SportsCap_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_SportsCap_Oracle:
  definition result.investment_value equals $350,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $210,000.00
  assertion result.startup_reduction_exact = 210000.0
```

```catala
#[test]
declaration scope Test_IB19_SportsCent_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_SportsCent_Oracle:
  definition result.investment_value equals $0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.007
```

```catala
#[test]
declaration scope Test_IB19_TurnoverZero_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_TurnoverZero_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_TurnoverBelow_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_TurnoverBelow_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $1,999,999.99
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_TurnoverAt_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_TurnoverAt_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_TurnoverAbove_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_TurnoverAbove_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.01
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_WealthZero_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_WealthZero_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_WealthBelow_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_WealthBelow_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_WealthAt_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_WealthAt_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $400,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_WealthAbove_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_WealthAbove_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $400,000.01
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_SharesZero_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_SharesZero_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_SharesBelow_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_SharesBelow_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.4999
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_SharesAt_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_SharesAt_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.50
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_SharesAbove_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_SharesAbove_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_IndividualBusiness_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_IndividualBusiness_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_EmploymentSameDay_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_EmploymentSameDay_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-08-31|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_EmploymentBeforeLimit_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_EmploymentBeforeLimit_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-28|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_EmploymentAtLimit_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_EmploymentAtLimit_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_EmploymentLate_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_EmploymentLate_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-03-01|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_NoEmployees_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_NoEmployees_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 0
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_TwoEmployees_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_TwoEmployees_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 2
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $50.00
  assertion result.startup_reduction_exact = 50.0
```

```catala
#[test]
declaration scope Test_IB19_RelatedPartners_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_RelatedPartners_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_FourYearBreach_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_FourYearBreach_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals false
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_OutsideKinship_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_OutsideKinship_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals false
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_MissingPurpose_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_MissingPurpose_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB19_PassiveBusiness_Oracle:
  output result scope Isd_illes_balears_donation_startup.BalearicIslandsIsdDonationStartup

scope Test_IB19_PassiveBusiness_Oracle:
  definition result.investment_value equals $100.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals false
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $100,000.00
  definition result.preexisting_wealth equals $100,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.descendant_or_collateral equals true
  definition result.deed_with_purpose equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```
