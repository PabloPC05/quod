> Using Isd_illes_balears_donation_retention

# W8-IB-17 · ISD 2026 · Illes Balears · Donaciones · mantenimiento empresarial

Art. 44. El donante cumple el requisito de edad al cumplir 60 años. La incapacidad permite acceder antes y el fallecimiento del adquirente dispensa del mantenimiento quinquenal.

El mantenimiento y la exención durante cinco años se reciben en retained_and_exempt. El mes para la complementaria queda fuera de esta interfaz. Como control documental, para un incumplimiento el 2 de noviembre de 2026, ese día y el 1 y 2 de diciembre están en plazo. El 3 de diciembre queda fuera.

```catala
#[test]
declaration scope Test_IB17_Age0_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_Age0_Oracle:
  definition result.donor_age equals 0
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false
```

```catala
#[test]
declaration scope Test_IB17_Age59_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_Age59_Oracle:
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false
```

```catala
#[test]
declaration scope Test_IB17_Age60_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_Age60_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true
```

```catala
#[test]
declaration scope Test_IB17_Age61_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_Age61_Oracle:
  definition result.donor_age equals 61
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true
```

```catala
#[test]
declaration scope Test_IB17_Incapacity_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_Incapacity_Oracle:
  definition result.donor_age equals 59
  definition result.donor_incapacitated equals true
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true
```

```catala
#[test]
declaration scope Test_IB17_NoManagement_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_NoManagement_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals false
  definition result.management_and_pay_ceased equals false
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = true
```

```catala
#[test]
declaration scope Test_IB17_ManagementContinues_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_ManagementContinues_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals false
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false
```

```catala
#[test]
declaration scope Test_IB17_EarlyLoss_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_EarlyLoss_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals false
  definition result.value_preserved equals true
  assertion result.retention_met = false
```

```catala
#[test]
declaration scope Test_IB17_DeathWithinFiveYears_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_DeathWithinFiveYears_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals true
  definition result.value_preserved equals true
  assertion result.retention_met = true
```

```catala
#[test]
declaration scope Test_IB17_ValueLost_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_ValueLost_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals true
  definition result.acquirer_died equals false
  definition result.value_preserved equals false
  assertion result.retention_met = false
```

```catala
#[test]
declaration scope Test_IB17_DeathAfterValueLost_Oracle:
  output result scope Isd_illes_balears_donation_retention.BalearicIslandsIsdDonationRetention

scope Test_IB17_DeathAfterValueLost_Oracle:
  definition result.donor_age equals 60
  definition result.donor_incapacitated equals false
  definition result.managed_business equals true
  definition result.management_and_pay_ceased equals true
  definition result.retained_and_exempt equals false
  definition result.acquirer_died equals true
  definition result.value_preserved equals false
  assertion result.retention_met = false
```
