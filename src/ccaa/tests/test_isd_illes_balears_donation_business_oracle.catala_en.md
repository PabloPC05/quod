> Using Isd_illes_balears_donation_business

# W8-IB-18 · ISD 2026 · Illes Balears · Donaciones · empresa y empleo

Arts. 41 a 44. Sobre 100,07 € se obtienen 95,0665 € por la vía ordinaria o 99,0693 € por la de empleo. La opción de empleo exige mantener la plantilla media y excluye la reducción ordinaria sobre el mismo activo.

El cumplimiento de los cinco años se acredita con retention_met y la plantilla mantenida. El mes para la complementaria no se calcula en este módulo. Como control documental, para un incumplimiento el 2 de noviembre de 2026, ese día y el 1 y 2 de diciembre están en plazo. El 3 de diciembre queda fuera.

```catala
#[test]
declaration scope Test_IB18_Negative_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_Negative_Oracle:
  definition result.exempt_business_value equals -$0.01
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB18_Zero_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_Zero_Oracle:
  definition result.exempt_business_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB18_Cent_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_Cent_Oracle:
  definition result.exempt_business_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0095
```

```catala
#[test]
declaration scope Test_IB18_Business_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_Business_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $95.07
  assertion result.family_business_reduction_exact = 95.0665
```

```catala
#[test]
declaration scope Test_IB18_SharesWithoutEmployment_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_SharesWithoutEmployment_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 0.0
  assertion result.family_business_reduction = $95.07
  assertion result.family_business_reduction_exact = 95.0665
```

```catala
#[test]
declaration scope Test_IB18_WorkforceBelow_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_WorkforceBelow_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.49
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB18_WorkforceEqual_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_WorkforceEqual_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $99.07
  assertion result.family_business_reduction_exact = 99.0693
```

```catala
#[test]
declaration scope Test_IB18_WorkforceAbove_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_WorkforceAbove_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.51
  assertion result.family_business_reduction = $99.07
  assertion result.family_business_reduction_exact = 99.0693
```

```catala
#[test]
declaration scope Test_IB18_OtherAcquirer_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_OtherAcquirer_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals false
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB18_RetentionFailed_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_RetentionFailed_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals false
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```

```catala
#[test]
declaration scope Test_IB18_EmploymentWithoutRetention_Oracle:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_IB18_EmploymentWithoutRetention_Oracle:
  definition result.exempt_business_value equals $100.07
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals false
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.5
  definition result.retained_workforce equals 2.5
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0
```
