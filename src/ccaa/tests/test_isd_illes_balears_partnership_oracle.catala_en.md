> Using Isd_illes_balears_partnership

# W8-IB-03 · ISD 2026 · Illes Balears · Parejas estables

ADR 084 · CCAA_ILLES_BALEARS 60

El artículo 60 pertenece a la sección 4.ª. La equiparación fiscal exige los requisitos de
pareja estable y la inscripción pública, incluso análoga extranjera, y los derechos de
viudedad se prueban con el conviviente supérstite.

La competencia se presupone conforme al ADR 084 §1. La restricción del artículo 56 a la
sección 3.ª no condiciona la equiparación tributaria del artículo 60.1.

```catala
#[test]
declaration scope Test_W8IB03_SurvivingPartner_Oracle:
  result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_SurvivingPartner_Oracle:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals true
  assertion (result.equivalent_spouse = true)
  assertion (result.widow_rights = true)

#[test]
declaration scope Test_W8IB03_RegisteredPartner_Oracle:
  result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_RegisteredPartner_Oracle:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals false
  assertion (result.equivalent_spouse = true)
  assertion (result.widow_rights = false)

#[test]
declaration scope Test_W8IB03_ForeignRegister_Oracle:
  result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_ForeignRegister_Oracle:
  definition result.civil_section_applies equals false
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals false
  assertion (result.equivalent_spouse = true)
  assertion (result.widow_rights = false)

#[test]
declaration scope Test_W8IB03_MissingRegistration_Oracle:
  result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_MissingRegistration_Oracle:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals true
  definition result.analogous_public_register equals false
  definition result.surviving_partner equals false
  assertion (result.equivalent_spouse = false)
  assertion (result.widow_rights = false)

#[test]
declaration scope Test_W8IB03_MissingRequirements_Oracle:
  result scope Isd_illes_balears_partnership.BalearicIslandsIsdPartnership

scope Test_W8IB03_MissingRequirements_Oracle:
  definition result.civil_section_applies equals true
  definition result.partnership_requirements equals false
  definition result.analogous_public_register equals true
  definition result.surviving_partner equals false
  assertion (result.equivalent_spouse = false)
  assertion (result.widow_rights = false)
```
