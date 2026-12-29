> Using Isd_illes_balears_inheritance_startup

# W8-IB-07 · Pruebas del Coder · constitución de empresas

Desde el 31 de agosto de 2026 los dieciocho meses vencen el 29 de febrero
de 2028. El contrato de cuatro años se contrasta vigente e incumplido.

```catala
#[test]
declaration scope Test_W8IB07_Coder_ZeroBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_ZeroBelow:
  definition result.investment_value equals -$0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_ZeroAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_ZeroAt:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_ZeroAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_ZeroAbove:
  definition result.investment_value equals $0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.005
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CashBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CashBelow:
  definition result.investment_value equals $199,999.99
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 99999.995
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CashAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CashAt:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CashAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CashAbove:
  definition result.investment_value equals $200,000.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CultureBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CultureBelow:
  definition result.investment_value equals $399,999.99
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion result.startup_reduction = $200,000.00
  assertion result.startup_reduction_exact = 199999.995
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SportBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SportBelow:
  definition result.investment_value equals $399,999.99
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $279,999.99
  assertion result.startup_reduction_exact = 279999.993
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_WealthBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_WealthBelow:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CultureAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CultureAt:
  definition result.investment_value equals $400,000.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion result.startup_reduction = $200,000.00
  assertion result.startup_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SportAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SportAt:
  definition result.investment_value equals $400,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $280,000.00
  assertion result.startup_reduction_exact = 280000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_WealthAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_WealthAt:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $400,000.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CultureAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CultureAbove:
  definition result.investment_value equals $400,000.01
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion result.startup_reduction = $200,000.00
  assertion result.startup_reduction_exact = 200000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SportAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SportAbove:
  definition result.investment_value equals $400,000.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $280,000.00
  assertion result.startup_reduction_exact = 280000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_WealthAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_WealthAbove:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $400,000.01
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_TurnoverBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_TurnoverBelow:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $1,999,999.99
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_TurnoverAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_TurnoverAt:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_TurnoverAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_TurnoverAbove:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.01
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_ZeroWealthTurnover:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_ZeroWealthTurnover:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_CultureCash:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_CultureCash:
  definition result.investment_value equals $300,000.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_WrongDestination:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_WrongDestination:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_BeforeAccrual:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_BeforeAccrual:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-08-30|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Accrual:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Accrual:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-08-31|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_NextDay:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_NextDay:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-09-01|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_BeforeLimit:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_BeforeLimit:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-28|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Limit:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Limit:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Late:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Late:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-03-01|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SharesZero:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SharesZero:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SharesBelow:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SharesBelow:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.4999
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SharesAt:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SharesAt:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SharesAbove:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SharesAbove:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_SoleTrader:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_SoleTrader:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_TwoEmployees:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_TwoEmployees:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 2
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $100,000.00
  assertion result.startup_reduction_exact = 100000.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Missing_active_business:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Missing_active_business:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals false
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Missing_local_employees:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Missing_local_employees:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 0
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Missing_unrelated_partners:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Missing_unrelated_partners:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Missing_four_year_commitments:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Missing_four_year_commitments:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals false
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_W8IB07_Coder_Missing_investing_heir:
  output result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Coder_Missing_investing_heir:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5001
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals false
  definition result.cultural_assets equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
```
