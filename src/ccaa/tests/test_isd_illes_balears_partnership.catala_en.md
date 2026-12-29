> Using Isd_illes_balears_partnership

# W8-IB-03 · Pruebas del Coder · Parejas estables

```catala
#[test]
declaration scope Test_W8IB03_Coder_Survivor:
  output result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_Coder_Survivor:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals true
  assertion result.equivalent_spouse = true
  assertion result.widow_rights = true
```

```catala
#[test]
declaration scope Test_W8IB03_Coder_InterVivos:
  output result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_Coder_InterVivos:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals false
  assertion result.equivalent_spouse = true
  assertion result.widow_rights = false
```

```catala
#[test]
declaration scope Test_W8IB03_Coder_MissingRegistration:
  output result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_Coder_MissingRegistration:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals false
  definition result.surviving_partner equals true
  assertion result.equivalent_spouse = false
  assertion result.widow_rights = false
```

```catala
#[test]
declaration scope Test_W8IB03_Coder_MissingRequirements:
  output result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_Coder_MissingRequirements:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals false
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals true
  assertion result.equivalent_spouse = false
  assertion result.widow_rights = false
```

```catala
#[test]
declaration scope Test_W8IB03_Coder_OutsideSection:
  output result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_Coder_OutsideSection:
  definition result.civil_section_applies equals false
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals true
  assertion result.equivalent_spouse = true
  assertion result.widow_rights = true
```
