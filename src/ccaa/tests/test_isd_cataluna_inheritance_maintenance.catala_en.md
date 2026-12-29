> Using Isd_cataluna_inheritance_maintenance

# W8-CT-04 · Pruebas de CataloniaIsdInheritanceMaintenance

```catala
#[test]
declaration scope Test_W8CT04_Coder_Retained:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_Retained:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_Loss:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_Loss:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $102.34

#[test]
declaration scope Test_W8CT04_Coder_FailedRetention:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_FailedRetention:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $102.34

#[test]
declaration scope Test_W8CT04_Coder_Outside:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_Outside:
  definition result.eligible_right equals false
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = false
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_CompulsoryLoss:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_CompulsoryLoss:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals true
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_ForceMajeure:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_ForceMajeure:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals true
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_Expropriation:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_Expropriation:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals true
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $2.34
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_AmountZero:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_AmountZero:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_AmountBelow:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_AmountBelow:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals -$0.01
  definition result.late_interest equals $0.00
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_AmountAt:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_AmountAt:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $0.00

#[test]
declaration scope Test_W8CT04_Coder_AmountAbove:
  output result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Coder_AmountAbove:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.01
  definition result.late_interest equals $0.00
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $0.01
```
