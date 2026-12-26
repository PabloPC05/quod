> Using Navarre_care_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-NA-31 Deducción por cuidado (Navarra)

```catala
#[test]
declaration scope Test_W2NA_31_Descendant_15:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction


scope Test_W2NA_31_Descendant_15:
  # Art. 62.9.c): Descendant_15; deducción = 75 por 100 de $100.00, sin límite de cuantía en el precepto.
  definition result.employer_social_security_contributions equals $100.00
  definition result.cared_person_completed_age equals 15
  definition result.cared_person_is_descendant equals true
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = true
  assertion result.care_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2NA_31_Descendant_16:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction


scope Test_W2NA_31_Descendant_16:
  # Art. 62.9.c): Descendant_16; deducción = 75 por 100 de $100.00, sin límite de cuantía en el precepto.
  definition result.employer_social_security_contributions equals $100.00
  definition result.cared_person_completed_age equals 16
  definition result.cared_person_is_descendant equals true
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = false
  assertion result.care_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA_31_Family_Minimum:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction


scope Test_W2NA_31_Family_Minimum:
  # Art. 62.9.c): Family_Minimum; deducción = 75 por 100 de $100.00, sin límite de cuantía en el precepto.
  definition result.employer_social_security_contributions equals $100.00
  definition result.cared_person_completed_age equals 30
  definition result.cared_person_is_descendant equals false
  definition result.cared_person_gives_right_to_family_minimum equals true
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = true
  assertion result.care_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2NA_31_Taxpayer_65:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction


scope Test_W2NA_31_Taxpayer_65:
  # Art. 62.9.c): Taxpayer_65; deducción = 75 por 100 de $100.00, sin límite de cuantía en el precepto.
  definition result.employer_social_security_contributions equals $100.00
  definition result.cared_person_completed_age equals 40
  definition result.cared_person_is_descendant equals false
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 65
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = true
  assertion result.care_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2NA_31_Taxpayer_Disability65:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction


scope Test_W2NA_31_Taxpayer_Disability65:
  # Art. 62.9.c): Taxpayer_Disability65; deducción = 75 por 100 de $100.00, sin límite de cuantía en el precepto.
  definition result.employer_social_security_contributions equals $100.00
  definition result.cared_person_completed_age equals 40
  definition result.cared_person_is_descendant equals false
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals AtLeast65
  assertion result.cared_person_qualifies = true
  assertion result.care_deduction = $75.00
```

```catala
#[test]
declaration scope Test_W2NA_31_Negative:
  output result scope Navarre_care_deduction.NavarreCareContributionsDeduction


scope Test_W2NA_31_Negative:
  # Art. 62.9.c): una cotización negativa no es una cotización satisfecha y no genera deducción.
  definition result.employer_social_security_contributions equals -$1.00
  definition result.cared_person_completed_age equals 15
  definition result.cared_person_is_descendant equals true
  definition result.cared_person_gives_right_to_family_minimum equals false
  definition result.taxpayer_completed_age equals 40
  definition result.taxpayer_disability_level equals None
  assertion result.cared_person_qualifies = true
  assertion result.care_deduction = $0.00
```
