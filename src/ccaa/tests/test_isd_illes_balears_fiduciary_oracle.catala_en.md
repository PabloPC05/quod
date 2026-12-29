> Using Isd_illes_balears_fiduciary

# W8-IB-02 · ISD 2026 · Illes Balears · Distribución y fiducia

ADR 084 · CCAA_ILLES_BALEARS 58

Se contrasta la atribución de bienes determinados por el testador o heredero distribuidor y
por el fiduciario. La mera identificación del bien no activa la remisión del artículo 58.

```catala
#[test]
declaration scope Test_W8IB02_Distribution_Oracle:
  result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Distribution_Oracle:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals true
  definition result.fiduciary_assignment equals false
  assertion (result.specific_assignment_rules = true)

#[test]
declaration scope Test_W8IB02_Fiduciary_Oracle:
  result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Fiduciary_Oracle:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals false
  definition result.fiduciary_assignment equals true
  assertion (result.specific_assignment_rules = true)

#[test]
declaration scope Test_W8IB02_Unallocated_Oracle:
  result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Unallocated_Oracle:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals false
  definition result.fiduciary_assignment equals false
  assertion (result.specific_assignment_rules = false)

#[test]
declaration scope Test_W8IB02_Undesignated_Oracle:
  result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_Undesignated_Oracle:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals false
  definition result.distribution_by_testator_or_heir equals true
  definition result.fiduciary_assignment equals false
  assertion (result.specific_assignment_rules = false)

#[test]
declaration scope Test_W8IB02_UndesignatedFiduciary_Oracle:
  result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_UndesignatedFiduciary_Oracle:
  definition result.civil_section_applies equals true
  definition result.designated_assets equals false
  definition result.distribution_by_testator_or_heir equals false
  definition result.fiduciary_assignment equals true
  assertion (result.specific_assignment_rules = false)

#[test]
declaration scope Test_W8IB02_OutsideSection_Oracle:
  result scope Isd_illes_balears_fiduciary.BalearicIslandsIsdFiduciary

scope Test_W8IB02_OutsideSection_Oracle:
  definition result.civil_section_applies equals false
  definition result.designated_assets equals true
  definition result.distribution_by_testator_or_heir equals false
  definition result.fiduciary_assignment equals true
  assertion (result.specific_assignment_rules = false)
```
