> Using Isd_illes_balears_inheritance_startup

# W8-IB-07 · ISD 2026 · Illes Balears · Sucesiones · constitución de empresas

ADR 084 · CCAA_ILLES_BALEARS 28 · CCAA_ILLES_BALEARS 28 bis · CCAA_ILLES_BALEARS 28 ter

Se distinguen los topes de inversión de 200.000 y 400.000 €, el patrimonio estrictamente
inferior a 400.000 € y la facturación máxima inclusiva. El 50 % de capital no basta en una
sociedad.

El plazo de dieciocho meses desde el 31 de agosto de 2026 termina el 29 de febrero de 2028. El
compromiso de cuatro años se recibe como hecho y el contrato no calcula el mes de
regularización.

```catala
#[test]
declaration scope Test_W8IB07_Negative_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Negative_Oracle:
  definition result.investment_value equals -$0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_Zero_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Zero_Oracle:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_Cent_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_Cent_Oracle:
  definition result.investment_value equals $0.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.01)
  assertion (result.startup_reduction_exact = 0.005)

#[test]
declaration scope Test_W8IB07_MoneyBelow_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_MoneyBelow_Oracle:
  definition result.investment_value equals $199,999.99
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $100,000.00)
  assertion (result.startup_reduction_exact = 99999.995)

#[test]
declaration scope Test_W8IB07_MoneyAt_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_MoneyAt_Oracle:
  definition result.investment_value equals $200,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $100,000.00)
  assertion (result.startup_reduction_exact = 100000.0)

#[test]
declaration scope Test_W8IB07_MoneyAbove_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_MoneyAbove_Oracle:
  definition result.investment_value equals $200,000.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $100,000.00)
  assertion (result.startup_reduction_exact = 100000.0)

#[test]
declaration scope Test_W8IB07_CulturalZero_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_CulturalZero_Oracle:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_CulturalBelow_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_CulturalBelow_Oracle:
  definition result.investment_value equals $399,999.99
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion (result.startup_reduction = $200,000.00)
  assertion (result.startup_reduction_exact = 199999.995)

#[test]
declaration scope Test_W8IB07_CulturalAt_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_CulturalAt_Oracle:
  definition result.investment_value equals $400,000.00
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion (result.startup_reduction = $200,000.00)
  assertion (result.startup_reduction_exact = 200000.0)

#[test]
declaration scope Test_W8IB07_CulturalAbove_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_CulturalAbove_Oracle:
  definition result.investment_value equals $400,000.01
  definition result.cultural_or_scientific equals true
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion (result.startup_reduction = $200,000.00)
  assertion (result.startup_reduction_exact = 200000.0)

#[test]
declaration scope Test_W8IB07_SportsZero_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SportsZero_Oracle:
  definition result.investment_value equals $0.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SportsBelow_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SportsBelow_Oracle:
  definition result.investment_value equals $399,999.99
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $279,999.99)
  assertion (result.startup_reduction_exact = 279999.993)

#[test]
declaration scope Test_W8IB07_SportsAt_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SportsAt_Oracle:
  definition result.investment_value equals $400,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $280,000.00)
  assertion (result.startup_reduction_exact = 280000.0)

#[test]
declaration scope Test_W8IB07_SportsAbove_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SportsAbove_Oracle:
  definition result.investment_value equals $400,000.01
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $280,000.00)
  assertion (result.startup_reduction_exact = 280000.0)

#[test]
declaration scope Test_W8IB07_WealthBelow_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_WealthBelow_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $399,999.99
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_WealthAt_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_WealthAt_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $400,000.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_WealthAbove_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_WealthAbove_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $400,000.01
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_TurnoverBelow_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_TurnoverBelow_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $1,999,999.99
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_TurnoverAt_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_TurnoverAt_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_TurnoverAbove_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_TurnoverAbove_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $2,000,000.01
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SameDay_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SameDay_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2026-08-31|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_BeforeDeadline_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_BeforeDeadline_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-28|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_LeapDayDeadline_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_LeapDayDeadline_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_AfterDeadline_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_AfterDeadline_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-03-01|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_NoEmployee_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_NoEmployee_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 0
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_TwoEmployees_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_TwoEmployees_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 2
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_PassiveBusiness_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_PassiveBusiness_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals false
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_OtherHeir_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_OtherHeir_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals false
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_FourYearsBreach_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_FourYearsBreach_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals false
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SharesZero_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SharesZero_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SharesFortyNine_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SharesFortyNine_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.49
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SharesBelow_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SharesBelow_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.4999
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SharesEqual_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SharesEqual_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.5
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SharesAbove_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SharesAbove_Oracle:
  definition result.investment_value equals $10,000.00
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
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_SharesFiftyOne_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SharesFiftyOne_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $5,000.00)
  assertion (result.startup_reduction_exact = 5000.0)

#[test]
declaration scope Test_W8IB07_RelatedPartners_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_RelatedPartners_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)

#[test]
declaration scope Test_W8IB07_SportsCompany_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_SportsCompany_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals true
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals true
  definition result.ownership_fraction equals 0.51
  definition result.unrelated_partners equals true
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals false
  assertion (result.startup_reduction = $7,000.00)
  assertion (result.startup_reduction_exact = 7000.0)

#[test]
declaration scope Test_W8IB07_WrongSectorForCulturalAssets_Oracle:
  result scope Isd_illes_balears_inheritance_startup.BalearicIslandsIsdInheritanceStartup

scope Test_W8IB07_WrongSectorForCulturalAssets_Oracle:
  definition result.investment_value equals $10,000.00
  definition result.cultural_or_scientific equals false
  definition result.sports equals false
  definition result.active_business equals true
  definition result.local_employees equals 1
  definition result.accrual_date equals |2026-08-31|
  definition result.employment_and_investment_date equals |2028-02-29|
  definition result.maximum_turnover equals $0.00
  definition result.preexisting_wealth equals $0.00
  definition result.original_shares equals false
  definition result.ownership_fraction equals 0.0
  definition result.unrelated_partners equals false
  definition result.four_year_commitments equals true
  definition result.investing_heir equals true
  definition result.cultural_assets equals true
  assertion (result.startup_reduction = $0.00)
  assertion (result.startup_reduction_exact = 0.0)
```
