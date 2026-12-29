> Using Isd_cataluna_inheritance_shares

# W8-CT-10 · Pruebas de CataloniaIsdInheritanceShares

```catala
#[test]
declaration scope Test_W8CT10_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_AmountZero:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_AmountBelow:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_AmountAt:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_AmountAbove:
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
  assertion result.shares_reduction = $0.01
  assertion result.shares_reduction_exact = 0.0057

#[test]
declaration scope Test_W8CT10_Coder_EquityZero:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_EquityZero:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_EquityBelow:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_EquityBelow:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_EquityAt:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_EquityAt:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_EquityAbove:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_EquityAbove:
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
  assertion result.shares_reduction = $95.00
  assertion result.shares_reduction_exact = 95.0

#[test]
declaration scope Test_W8CT10_Coder_IndividualZero:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_IndividualZero:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_IndividualBelow:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_IndividualBelow:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_IndividualAt:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_IndividualAt:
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
  assertion result.shares_reduction = $57.00
  assertion result.shares_reduction_exact = 57.0

#[test]
declaration scope Test_W8CT10_Coder_IndividualAbove:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_IndividualAbove:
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
  assertion result.shares_reduction = $57.00
  assertion result.shares_reduction_exact = 57.0

#[test]
declaration scope Test_W8CT10_Coder_FamilyZero:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_FamilyZero:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_FamilyBelow:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_FamilyBelow:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.1999
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_FamilyAt:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_FamilyAt:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion result.shares_reduction = $57.00
  assertion result.shares_reduction_exact = 57.0

#[test]
declaration scope Test_W8CT10_Coder_FamilyAbove:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_FamilyAbove:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $20.00
  definition result.net_equity equals $100.00
  definition result.passive_company equals false
  definition result.collective_investment equals false
  definition result.individual_share equals 0.0
  definition result.family_share equals 0.2001
  definition result.director equals true
  definition result.direction_income_share equals 0.5
  definition result.retention_met equals true
  definition result.eligible_relative equals true
  definition result.worker_owned equals false
  assertion result.shares_reduction = $57.00
  assertion result.shares_reduction_exact = 57.0

#[test]
declaration scope Test_W8CT10_Coder_DirectionZero:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_DirectionZero:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_DirectionBelow:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_DirectionBelow:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_DirectionAt:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_DirectionAt:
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
  assertion result.shares_reduction = $57.00
  assertion result.shares_reduction_exact = 57.0

#[test]
declaration scope Test_W8CT10_Coder_DirectionAbove:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_DirectionAbove:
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
  assertion result.shares_reduction = $57.00
  assertion result.shares_reduction_exact = 57.0

#[test]
declaration scope Test_W8CT10_Coder_WorkerOwned:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_WorkerOwned:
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
  assertion result.shares_reduction = $58.20
  assertion result.shares_reduction_exact = 58.2

#[test]
declaration scope Test_W8CT10_Coder_WrongLink:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_WrongLink:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_Passive:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_Passive:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_Collective:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_Collective:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_DebtExhaustsAssets:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_DebtExhaustsAssets:
  definition result.share_value equals $100.00
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $85.00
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_SingleRounding:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_SingleRounding:
  definition result.share_value equals $0.01
  definition result.operating_assets equals $80.00
  definition result.activity_debts equals $30.00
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.00475

#[test]
declaration scope Test_W8CT10_Coder_WithoutDirector:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_WithoutDirector:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0

#[test]
declaration scope Test_W8CT10_Coder_WithoutRetentionMet:
  output result scope Isd_cataluna_inheritance_shares.CataloniaIsdInheritanceShares

scope Test_W8CT10_Coder_WithoutRetentionMet:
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
  assertion result.shares_reduction = $0.00
  assertion result.shares_reduction_exact = 0.0
```
