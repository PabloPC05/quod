> Using Navarre_care_deduction
> Using Fiscal_types

# Tests coder W2-NA-31

```catala
#[test]
declaration scope Test_NA31_ChildAge:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction
scope Test_NA31_ChildAge:
  definition result.employer_social_security_contributions equals $100.00
  definition result.cared_person_completed_age equals 15
  definition result.cared_person_is_descendant equals true
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = true
  assertion result.care_deduction = $75.00

#[test]
declaration scope Test_NA31_Negative:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction
scope Test_NA31_Negative:
  definition result.employer_social_security_contributions equals -$1.00
  definition result.cared_person_completed_age equals 16
  definition result.cared_person_is_descendant equals true
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 64
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = false
  assertion result.care_deduction = $0.00
```
