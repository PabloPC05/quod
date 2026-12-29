> Using Isd_cataluna_donation_maintenance

# W8-CT-21 — Pruebas del Coder

```catala
#[test]
declaration scope Ct21Tax0Below:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Tax0Below:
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
declaration scope Ct21Tax0At:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Tax0At:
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
declaration scope Ct21Tax0Above:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Tax0Above:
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

#[test]
declaration scope Ct21Ordinary:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Ordinary:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $10.00
  definition result.late_interest equals $1.00
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Ct21Excluded:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Excluded:
  definition result.eligible_right equals false
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals true
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $10.00
  definition result.late_interest equals $1.00
  assertion result.retention_met = false
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Ct21Breach:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Breach:
  definition result.eligible_right equals true
  definition result.substantial_loss equals false
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $10.00
  definition result.late_interest equals $1.00
  assertion result.retention_met = false
  assertion result.amendment_required = true
  assertion result.amount_due = $11.00

#[test]
declaration scope Ct21Expropriation:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Expropriation:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals true
  definition result.compulsory_loss equals false
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $10.00
  definition result.late_interest equals $1.00
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Ct21Compulsory_Loss:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Compulsory_Loss:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals true
  definition result.force_majeure equals false
  definition result.unpaid_tax equals $10.00
  definition result.late_interest equals $1.00
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00

#[test]
declaration scope Ct21Force_Majeure:
  output result scope Isd_cataluna_donation_maintenance.CataloniaIsdDonationMaintenance

scope Ct21Force_Majeure:
  definition result.eligible_right equals true
  definition result.substantial_loss equals true
  definition result.specific_retention_met equals false
  definition result.expropriation equals false
  definition result.compulsory_loss equals false
  definition result.force_majeure equals true
  definition result.unpaid_tax equals $10.00
  definition result.late_interest equals $1.00
  assertion result.retention_met = true
  assertion result.amendment_required = false
  assertion result.amount_due = $0.00
```
