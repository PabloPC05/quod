> Using Isd_illes_balears_succession_titles

# W8-IB-01 · Pruebas del Coder · Pactos sucesorios

```catala
#[test]
declaration scope Test_W8IB01_Coder_MallorcaMenorca:
  output result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_Coder_MallorcaMenorca:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals true
  definition result.title_two_agreement equals true
  definition result.title_three_agreement equals false
  assertion result.succession_title = true
  assertion result.civil_section_applies = true
```

```catala
#[test]
declaration scope Test_W8IB01_Coder_EivissaFormentera:
  output result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_Coder_EivissaFormentera:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals true
  definition result.title_two_agreement equals false
  definition result.title_three_agreement equals true
  assertion result.succession_title = true
  assertion result.civil_section_applies = true
```

```catala
#[test]
declaration scope Test_W8IB01_Coder_OtherTitle:
  output result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_Coder_OtherTitle:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals true
  definition result.title_two_agreement equals false
  definition result.title_three_agreement equals false
  assertion result.succession_title = false
  assertion result.civil_section_applies = true
```

```catala
#[test]
declaration scope Test_W8IB01_Coder_OtherCivilLaw:
  output result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_Coder_OtherCivilLaw:
  definition result.balearic_civil_law equals false
  definition result.regional_competence equals true
  definition result.title_two_agreement equals true
  definition result.title_three_agreement equals false
  assertion result.succession_title = false
  assertion result.civil_section_applies = false
```

```catala
#[test]
declaration scope Test_W8IB01_Coder_OtherAuthority:
  output result scope Isd_illes_balears_succession_titles.BalearicIslandsIsdSuccessionTitles

scope Test_W8IB01_Coder_OtherAuthority:
  definition result.balearic_civil_law equals true
  definition result.regional_competence equals false
  definition result.title_two_agreement equals true
  definition result.title_three_agreement equals false
  assertion result.succession_title = false
  assertion result.civil_section_applies = false
```
