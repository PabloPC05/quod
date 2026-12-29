> Using Isd_illes_balears_donation_retention

# W8-IB-17 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB17_Age0:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_Age0:
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false

#[test]
declaration scope Test_W8IB17_Age59:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_Age59:
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false

#[test]
declaration scope Test_W8IB17_Age60:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_Age60:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true

#[test]
declaration scope Test_W8IB17_Age61:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_Age61:
  definition result.donor_age equals 61
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true

#[test]
declaration scope Test_W8IB17_Incapacity:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_Incapacity:
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals true
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true

#[test]
declaration scope Test_W8IB17_OnlyBoardMember:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_OnlyBoardMember:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals false
  definition result.management_and_pay_ceased equals false
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true

#[test]
declaration scope Test_W8IB17_StillPaid:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_StillPaid:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals false
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false

#[test]
declaration scope Test_W8IB17_BeforeFiveYears:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_BeforeFiveYears:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false

#[test]
declaration scope Test_W8IB17_EarlyDeath:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_EarlyDeath:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals true
  definition result.value_preserved equals true
  assertion result.retention_met = true

#[test]
declaration scope Test_W8IB17_DeathStillRequiresPreservation:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_DeathStillRequiresPreservation:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals true
  definition result.value_preserved equals false
  assertion result.retention_met = false

#[test]
declaration scope Test_W8IB17_DeathStillRequiresAge:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_W8IB17_DeathStillRequiresAge:
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals true
  definition result.value_preserved equals true
  assertion result.retention_met = false
```
