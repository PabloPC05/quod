> Using Isd_cataluna_donation_maintenance

# W8-CT-21 · ISD 2026 · Cataluña · Donaciones · permanencia · Oracle

Se separan la pérdida sustancial y el incumplimiento del plazo. Cada salvedad del art. 632-19.3 evita la regularización, incluso si concurren ambos hechos.

```catala

#[test]
declaration scope Test_W8CT21_bare_ownership_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_bare_ownership_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)

#[test]
declaration scope Test_W8CT21_outside_scope_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_outside_scope_Oracle:
  definition result.eligible_right equals false
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)

#[test]
declaration scope Test_W8CT21_value_loss_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_value_loss_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $157.25)

#[test]
declaration scope Test_W8CT21_early_disposal_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_early_disposal_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $157.25)

#[test]
declaration scope Test_W8CT21_expropriation_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_expropriation_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals true
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)

#[test]
declaration scope Test_W8CT21_compulsory_loss_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_compulsory_loss_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals true
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)

#[test]
declaration scope Test_W8CT21_force_majeure_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_force_majeure_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals true
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $7.25
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)

#[test]
declaration scope Test_W8CT21_unpaid_below_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_unpaid_below_Oracle:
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

#[test]
declaration scope Test_W8CT21_unpaid_at_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_unpaid_at_Oracle:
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

#[test]
declaration scope Test_W8CT21_unpaid_above_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_unpaid_above_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $0.01
  definition result.late_interest equals $0.00
  assertion (result.retention_met = true)
  assertion (result.amendment_required = false)
  assertion (result.amount_due = $0.00)

#[test]
declaration scope Test_W8CT21_balance_without_interest_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_balance_without_interest_Oracle:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $150.00
  definition result.late_interest equals $0.00
  assertion (result.retention_met = false)
  assertion (result.amendment_required = true)
  assertion (result.amount_due = $150.00)

#[test]
declaration scope Test_W8CT21_cent_due_Oracle:
  result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Test_W8CT21_cent_due_Oracle:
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
