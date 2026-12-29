> Using Isd_illes_balears_donation_business

# W8-IB-18 · Coder · ADR 084

```catala
#[test]
declaration scope Test_W8IB18_Zero:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_Zero:
  definition result.exempt_business_value equals $0.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_W8IB18_Below:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_Below:
  definition result.exempt_business_value equals -$0.01
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.00

#[test]
declaration scope Test_W8IB18_Above:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_Above:
  definition result.exempt_business_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0095

#[test]
declaration scope Test_W8IB18_Ordinary:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_Ordinary:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8IB18_NoFamily:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_NoFamily:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals false
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB18_RetentionFailed:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_RetentionFailed:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals false
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB18_EmploymentRetentionFailed:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_EmploymentRetentionFailed:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals false
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB18_EmploymentZero:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_EmploymentZero:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 0.0
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB18_EmploymentBelow:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_EmploymentBelow:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 1.99
  assertion result.family_business_reduction = $0.00
  assertion result.family_business_reduction_exact = 0.0

#[test]
declaration scope Test_W8IB18_EmploymentAt:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_EmploymentAt:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_W8IB18_EmploymentAbove:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_EmploymentAbove:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.01
  assertion result.family_business_reduction = $99.00
  assertion result.family_business_reduction_exact = 99.0

#[test]
declaration scope Test_W8IB18_WorkforceIrrelevant:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_WorkforceIrrelevant:
  definition result.exempt_business_value equals $100.00
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals false
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 0.0
  assertion result.family_business_reduction = $95.00
  assertion result.family_business_reduction_exact = 95.0

#[test]
declaration scope Test_W8IB18_ExactEmployment:
  output result scope Isd_illes_balears_donation_business.BalearicIslandsIsdDonationBusiness

scope Test_W8IB18_ExactEmployment:
  definition result.exempt_business_value equals $0.01
  definition result.spouse_or_descendant equals true
  definition result.retention_met equals true
  definition result.employment_option equals true
  definition result.initial_workforce equals 2.0
  definition result.retained_workforce equals 2.0
  assertion result.family_business_reduction = $0.01
  assertion result.family_business_reduction_exact = 0.0099
```
