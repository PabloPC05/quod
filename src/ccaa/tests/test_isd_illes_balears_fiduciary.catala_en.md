> Using Isd_illes_balears_fiduciary

# W8-IB-02 · Pruebas del Coder · Distribución y fiducia

```catala
#[test]
declaration scope Test_W8IB02_Coder_Distribution:
  output result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Coder_Distribution:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals true
  definition result.fiduciary_assignment equals false
  assertion result.specific_assignment_rules = true
```

```catala
#[test]
declaration scope Test_W8IB02_Coder_Fiduciary:
  output result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Coder_Fiduciary:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals false
  definition result.fiduciary_assignment equals true
  assertion result.specific_assignment_rules = true
```

```catala
#[test]
declaration scope Test_W8IB02_Coder_NoAssignment:
  output result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Coder_NoAssignment:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals false
  definition result.fiduciary_assignment equals false
  assertion result.specific_assignment_rules = false
```

```catala
#[test]
declaration scope Test_W8IB02_Coder_Undesignated:
  output result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Coder_Undesignated:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals false
  definition result.distribution_by_testator_or_heir equals true
  definition result.fiduciary_assignment equals false
  assertion result.specific_assignment_rules = false
```

```catala
#[test]
declaration scope Test_W8IB02_Coder_OutsideSection:
  output result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Coder_OutsideSection:
  definition result.civil_section_applies equals false
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals true
  definition result.fiduciary_assignment equals false
  assertion result.specific_assignment_rules = false
```
