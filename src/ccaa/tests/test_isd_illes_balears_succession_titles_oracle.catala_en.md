> Using Isd_illes_balears_succession_titles

# W8-IB-01 · ISD 2026 · Illes Balears · Pactos sucesorios

ADR 084 · CCAA_ILLES_BALEARS 56 · CCAA_ILLES_BALEARS 57 · CCAA_ILLES_BALEARS 59

Los pactos de los títulos II y III dan acceso por separado al régimen sucesorio. El ámbito de
la sección exige tanto derecho civil balear como competencia autonómica.

```catala
#[test]
declaration scope Test_W8IB01_MallorcaMenorca_Oracle:
  result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_MallorcaMenorca_Oracle:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals true
  definition result.title_two_agreement equals true
  definition result.title_three_agreement equals false
  assertion (result.succession_title = true)
  assertion (result.civil_section_applies = true)

#[test]
declaration scope Test_W8IB01_EivissaFormentera_Oracle:
  result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_EivissaFormentera_Oracle:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals true
  definition result.title_two_agreement equals false
  definition result.title_three_agreement equals true
  assertion (result.succession_title = true)
  assertion (result.civil_section_applies = true)

#[test]
declaration scope Test_W8IB01_WithoutAgreement_Oracle:
  result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_WithoutAgreement_Oracle:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals true
  definition result.title_two_agreement equals false
  definition result.title_three_agreement equals false
  assertion (result.succession_title = false)
  assertion (result.civil_section_applies = true)

#[test]
declaration scope Test_W8IB01_OtherCivilLaw_Oracle:
  result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_OtherCivilLaw_Oracle:
  definition result.balearic_civil_law equals false
  definition result.regional_competence equals true
  definition result.title_two_agreement equals true
  definition result.title_three_agreement equals false
  assertion (result.succession_title = false)
  assertion (result.civil_section_applies = false)

#[test]
declaration scope Test_W8IB01_OtherAdministration_Oracle:
  result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_OtherAdministration_Oracle:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals false
  definition result.title_two_agreement equals false
  definition result.title_three_agreement equals true
  assertion (result.succession_title = false)
  assertion (result.civil_section_applies = false)

#[test]
declaration scope Test_W8IB01_OutsideSection_Oracle:
  result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_OutsideSection_Oracle:
  definition result.balearic_civil_law equals false
  definition result.regional_competence equals false
  definition result.title_two_agreement equals false
  definition result.title_three_agreement equals false
  assertion (result.succession_title = false)
  assertion (result.civil_section_applies = false)
```
