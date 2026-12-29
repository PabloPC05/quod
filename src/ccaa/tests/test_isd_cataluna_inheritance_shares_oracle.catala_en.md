> Using Isd_cataluna_inheritance_shares

# W8-CT-10 · participaciones familiares

Los arts. 631-10, 631-11 y 631-14 aplican el 95 % o el 97 % en sociedad laboral. El valor afecto de 100 € con activos de 80 €, deudas de 20 € y patrimonio neto de 100 € es 60 €. Parentesco hasta tercer grado y mantenimiento quinquenal se reciben acreditados.

```catala
#[test]
declaration scope Test_W8CT10_NetOperatingAssets_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_NetOperatingAssets_Oracle:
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
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_FullValue_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_FullValue_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $95.00)
  assertion (result.shares_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT10_CappedRatio_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_CappedRatio_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $95.00)
  assertion (result.shares_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT10_NetDebt_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_NetDebt_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_NegativeEquity_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_NegativeEquity_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_ZeroEquity_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_ZeroEquity_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_CentEquity_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_CentEquity_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $95.00)
  assertion (result.shares_reduction_exact = 95.0)
```

```catala
#[test]
declaration scope Test_W8CT10_NegativeShares_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_NegativeShares_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_NoShares_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_NoShares_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_CentShares_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_CentShares_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.01)
  assertion (result.shares_reduction_exact = 0.0057)
```

```catala
#[test]
declaration scope Test_W8CT10_SingleRounding_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_SingleRounding_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.00494)
```

```catala
#[test]
declaration scope Test_W8CT10_Passive_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Passive_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_CollectiveInvestment_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_CollectiveInvestment_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_NonDirector_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_NonDirector_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_EarlyDisposal_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_EarlyDisposal_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_WrongKinship_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_WrongKinship_Oracle:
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
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_ZeroIndividual_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_ZeroIndividual_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_BelowIndividual_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_BelowIndividual_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_AtIndividual_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_AtIndividual_Oracle:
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
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_AboveIndividual_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_AboveIndividual_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_ZeroFamily_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_ZeroFamily_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_BelowFamily_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_BelowFamily_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_AtFamily_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_AtFamily_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_AboveFamily_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_AboveFamily_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_ZeroRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_ZeroRemuneration_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_BelowRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_BelowRemuneration_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $0.00)
  assertion (result.shares_reduction_exact = 0.0)
```

```catala
#[test]
declaration scope Test_W8CT10_AtRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_AtRemuneration_Oracle:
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
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_AboveRemuneration_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_AboveRemuneration_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion (result.shares_reduction = $57.00)
  assertion (result.shares_reduction_exact = 57.0)
```

```catala
#[test]
declaration scope Test_W8CT10_WorkerOwned_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_WorkerOwned_Oracle:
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
  definition result.worker_owned equals true
  assertion (result.shares_reduction = $58.20)
  assertion (result.shares_reduction_exact = 58.2)
```

```catala
#[test]
declaration scope Test_W8CT10_WorkerOwnedFullValue_Oracle:
  result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_WorkerOwnedFullValue_Oracle:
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
  definition result.eligible_relative equals true
  definition result.worker_owned equals true
  assertion (result.shares_reduction = $97.00)
  assertion (result.shares_reduction_exact = 97.0)
```
