> Using Isd_aragon_inheritance_startup

# W8-AR-09 · Coder · ADR 084

```catala
#[test]
declaration scope Test_AragonIsdInheritanceStartup_ValueZero:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_ValueZero:
  definition result.invested_amount equals $0.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.00
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_ValueBelow:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_ValueBelow:
  definition result.invested_amount equals -$0.01
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.00
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_ValueAt:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_ValueAt:
  definition result.invested_amount equals $0.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.00
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_ValueAbove:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_ValueAbove:
  definition result.invested_amount equals $0.01
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.01
  assertion result.startup_reduction_exact = 0.0099
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_RateZero:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_RateZero:
  definition result.invested_amount equals $0.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.00
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_RateBelow:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_RateBelow:
  definition result.invested_amount equals $99.99
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $98.99
  assertion result.startup_reduction_exact = 98.9901
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_RateAt:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_RateAt:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.00
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_RateAbove:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_RateAbove:
  definition result.invested_amount equals $100.01
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.01
  assertion result.startup_reduction_exact = 99.0099
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Month18Day0:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Month18Day0:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2026-08-30|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Month18Day1:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Month18Day1:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2026-08-31|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Month18Day2:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Month18Day2:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-28|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Month18Day3:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Month18Day3:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Month18Day4:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Month18Day4:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-03-01|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Jobs0:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Jobs0:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 0
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Jobs1:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Jobs1:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Jobs2:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Jobs2:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 2
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Retention0:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Retention0:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Retention4:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Retention4:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Retention5:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Retention5:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Retention6:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Retention6:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $99.00
  assertion result.startup_reduction_exact = 99.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Passive:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Passive:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals false
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Late:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Late:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals false
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_NotInvestor:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_NotInvestor:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals false
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_Family:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_Family:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals true
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

#[test]
declaration scope Test_AragonIsdInheritanceStartup_HousingReduction:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_HousingReduction:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals true
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = true

#[test]
declaration scope Test_AragonIsdInheritanceStartup_HousingBonus:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_HousingBonus:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = true

#[test]
declaration scope Test_AragonIsdInheritanceStartup_BothSignals:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_BothSignals:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals true
  definition result.housing_bonus_elected equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = true

#[test]
declaration scope Test_AragonIsdInheritanceStartup_HousingOnly:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_HousingOnly:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals true
  definition result.elected_in_time equals false
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals true
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false

# ADR 084 §2. El plazo especial corresponde al llamador. Se comprueba
# por separado del recálculo de la reducción tras el incumplimiento.
#[test]
declaration scope Test_AragonIsdInheritanceStartup_SpecialMonthSameDay:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_SpecialMonthSameDay:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
  assertion (|2027-01-31| <= (Date.add_round_down of |2027-01-31|, 1 month)) = true

#[test]
declaration scope Test_AragonIsdInheritanceStartup_SpecialMonthBefore:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_SpecialMonthBefore:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
  assertion (|2027-02-27| <= (Date.add_round_down of |2027-01-31|, 1 month)) = true

#[test]
declaration scope Test_AragonIsdInheritanceStartup_SpecialMonthAt:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_SpecialMonthAt:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
  assertion (|2027-02-28| <= (Date.add_round_down of |2027-01-31|, 1 month)) = true

#[test]
declaration scope Test_AragonIsdInheritanceStartup_SpecialMonthAfter:
  output result scope Isd_aragon_inheritance_startup.AragonIsdInheritanceStartup

scope Test_AragonIsdInheritanceStartup_SpecialMonthAfter:
  definition result.invested_amount equals $100.00
  definition result.accrual_date equals |2026-08-31|
  definition result.investment_date equals |2028-02-29|
  definition result.active_business equals true
  definition result.other_full_time_workers equals 1
  definition result.jobs_and_activity_retained equals false
  definition result.elected_in_time equals true
  definition result.investing_heir equals true
  definition result.family_option equals false
  definition result.article_131_8_option equals false
  definition result.housing_bonus_elected equals false
  assertion result.startup_reduction = $0.00
  assertion result.startup_reduction_exact = 0.0
  assertion result.cross_reference_review = false
  assertion (|2027-03-01| <= (Date.add_round_down of |2027-01-31|, 1 month)) = false
```
