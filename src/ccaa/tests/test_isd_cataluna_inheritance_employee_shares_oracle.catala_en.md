> Using Isd_cataluna_inheritance_employee_shares

# W8-CT-11 · participaciones de trabajadores

Los arts. 631-15 y 631-16 mantienen el 95 % en la sociedad laboral. La participación resultante debe superar el 25 % en ella y el 50 % en la ordinaria. La remuneración de dirección sí admite igualdad.

```catala
#[test]
declaration scope Test_W8CT11_NetOperatingAssets_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_NetOperatingAssets_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_FullValue_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_FullValue_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $120.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $95.00)
  assertion (result.employee_shares_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT11_CappedRatio_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_CappedRatio_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $130.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $95.00)
  assertion (result.employee_shares_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT11_NetDebt_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_NetDebt_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $19.99
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_NegativeEquity_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_NegativeEquity_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals -$0.01
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_ZeroEquity_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_ZeroEquity_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $0.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_CentEquity_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_CentEquity_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $0.01
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $95.00)
  assertion (result.employee_shares_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT11_NegativeShares_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_NegativeShares_Oracle:
  definition result.share_value equals -$0.01
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_NoShares_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_NoShares_Oracle:
  definition result.share_value equals $0.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_CentShares_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_CentShares_Oracle:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.01)
  assertion (result.employee_shares_reduction_exact = 0.0057)
```

```catala
#[test]
declaration scope Test_W8CT11_SingleRounding_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_SingleRounding_Oracle:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $72.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.00494)
```

```catala
#[test]
declaration scope Test_W8CT11_Passive_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Passive_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals true
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_CollectiveInvestment_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_CollectiveInvestment_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals true
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_NonDirector_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_NonDirector_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals false
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_EarlyDisposal_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_EarlyDisposal_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals false
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_WrongKinship_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_WrongKinship_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_ZeroIndividual_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_ZeroIndividual_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_BelowIndividual_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_BelowIndividual_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0499
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AtIndividual_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AtIndividual_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AboveIndividual_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AboveIndividual_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0501
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_ZeroFamily_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_ZeroFamily_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_BelowFamily_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_BelowFamily_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.1999
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AtFamily_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AtFamily_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AboveFamily_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AboveFamily_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.04
  definition result.family_share equals 0.2001
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_ZeroRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_ZeroRemuneration_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.0
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_BelowRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_BelowRemuneration_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.4999
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AtRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AtRemuneration_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AboveRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AboveRemuneration_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5001
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_ZeroControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_ZeroControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.0
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_BelowControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_BelowControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.4999
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AtControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AtControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AboveControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AboveControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_ZeroWorkerControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_ZeroWorkerControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.0
  definition result.worker_owned equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_BelowWorkerControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_BelowWorkerControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.2499
  definition result.worker_owned equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AtWorkerControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AtWorkerControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.25
  definition result.worker_owned equals true
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_AboveWorkerControl_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_AboveWorkerControl_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.2501
  definition result.worker_owned equals true
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Service0_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Service0_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 0
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Service9_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Service9_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 9
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Service10_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Service10_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Service11_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Service11_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 11
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Management0_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Management0_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 0
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Management4_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Management4_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 4
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $0.00)
  assertion (result.employee_shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Management5_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Management5_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 5
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT11_Management6_Oracle:
  result scope Isd_cataluna_inheritance_employee_shares.CataloniaIsdInheritanceEmployeeShares

scope Test_W8CT11_Management6_Oracle:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.05
  definition result.family_share equals 0.0
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals false
  definition result.service_years equals 10
  definition result.management_years equals 6
  definition result.resulting_share equals 0.5001
  definition result.worker_owned equals false
  assertion (result.employee_shares_reduction = $57.00)
  assertion (result.employee_shares_reduction_exact = 57.0)
```
