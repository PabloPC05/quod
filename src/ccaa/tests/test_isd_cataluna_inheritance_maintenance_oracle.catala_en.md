> Using Isd_cataluna_inheritance_maintenance

# W8-CT-04 · permanencia

El art. 631-33 exige diferencia e intereses cuando se incumple el mantenimiento. Se contrastan por separado las tres causas de pérdida exceptuadas.

```catala
#[test]
declaration scope Test_W8CT04_Retained_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Retained_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $4.09
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT04_Loss_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Loss_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $4.09
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $104.09)
```

```catala
#[test]
declaration scope Test_W8CT04_Breach_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Breach_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $4.09
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $104.09)
```

```catala
#[test]
declaration scope Test_W8CT04_Expropriation_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_Expropriation_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals true
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $4.09
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT04_CompulsoryLoss_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_CompulsoryLoss_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals true
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $4.09
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT04_ForceMajeure_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_ForceMajeure_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals true
  definition result.unpaid_tax equals $100.00
  definition result.late_interest equals $4.09
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT04_NoLossOrDebt_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_NoLossOrDebt_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.00
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT04_NegativeWithoutBreach_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_NegativeWithoutBreach_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals -$0.01
  definition result.late_interest equals $0.00
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)
```

```catala
#[test]
declaration scope Test_W8CT04_OneCentInterest_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_OneCentInterest_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.00
  definition result.late_interest equals $0.01
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $0.01)
```

```catala
#[test]
declaration scope Test_W8CT04_OneCentTax_Oracle:
  result scope Isd_cataluna_inheritance_maintenance.CataloniaIsdInheritanceMaintenance

scope Test_W8CT04_OneCentTax_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.01
  definition result.late_interest equals $0.00
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $0.01)
```
