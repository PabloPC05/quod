> Using Isd_andalucia_inheritance_personal
> Using Fiscal_types
> Using Isd_state_tariff_and_tax

# W8-AN-02 · Oracle · Sucesiones · vivienda y reducciones personales

Ley 5/2021, arts. 2, 3 y 27–29, DT primera y ADR 083 §§2–3. Los anexos,
la ocupación y el grado llegan depurados. Las cifras de los casos son individuales.

El máximo individual de 122.606,47 € se aplica al resultado del 99 %.
Con 123.844,92 € se obtienen 122.606,4708 € antes del límite.

```catala
#[test]
declaration scope Test_W8AN02_HomeCap_Oracle:
  zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  cent scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  rate_below scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  rate_at scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  rate_above scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  below scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  limit scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  above scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  before_cap scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  at_cap scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  past_cap scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  large scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_HomeCap_Oracle:
  definition zero.habitual_home_value equals $0.00
  definition zero.home_direct_relative_or_spouse equals true
  definition zero.collateral_relative equals false
  definition zero.completed_age equals 40
  definition zero.cohabitation_years equals 0
  definition zero.home_retention_met equals true
  assertion zero.habitual_home_reduction = $0.00

  definition cent.habitual_home_value equals $0.01
  definition cent.home_direct_relative_or_spouse equals true
  definition cent.collateral_relative equals false
  definition cent.completed_age equals 40
  definition cent.cohabitation_years equals 0
  definition cent.home_retention_met equals true
  assertion cent.habitual_home_reduction = $0.01

  definition rate_below.habitual_home_value equals $99.99
  definition rate_below.home_direct_relative_or_spouse equals true
  definition rate_below.collateral_relative equals false
  definition rate_below.completed_age equals 40
  definition rate_below.cohabitation_years equals 0
  definition rate_below.home_retention_met equals true
  assertion rate_below.habitual_home_reduction = $98.99

  definition rate_at.habitual_home_value equals $100.00
  definition rate_at.home_direct_relative_or_spouse equals true
  definition rate_at.collateral_relative equals false
  definition rate_at.completed_age equals 40
  definition rate_at.cohabitation_years equals 0
  definition rate_at.home_retention_met equals true
  assertion rate_at.habitual_home_reduction = $99.00

  definition rate_above.habitual_home_value equals $100.01
  definition rate_above.home_direct_relative_or_spouse equals true
  definition rate_above.collateral_relative equals false
  definition rate_above.completed_age equals 40
  definition rate_above.cohabitation_years equals 0
  definition rate_above.home_retention_met equals true
  assertion rate_above.habitual_home_reduction = $99.01

  definition below.habitual_home_value equals $122,606.46
  definition below.home_direct_relative_or_spouse equals true
  definition below.collateral_relative equals false
  definition below.completed_age equals 40
  definition below.cohabitation_years equals 0
  definition below.home_retention_met equals true
  assertion below.habitual_home_reduction = $121,380.40

  definition limit.habitual_home_value equals $122,606.47
  definition limit.home_direct_relative_or_spouse equals true
  definition limit.collateral_relative equals false
  definition limit.completed_age equals 40
  definition limit.cohabitation_years equals 0
  definition limit.home_retention_met equals true
  assertion limit.habitual_home_reduction = $121,380.41

  definition above.habitual_home_value equals $122,606.48
  definition above.home_direct_relative_or_spouse equals true
  definition above.collateral_relative equals false
  definition above.completed_age equals 40
  definition above.cohabitation_years equals 0
  definition above.home_retention_met equals true
  assertion above.habitual_home_reduction = $121,380.42

  definition before_cap.habitual_home_value equals $123,844.91
  definition before_cap.home_direct_relative_or_spouse equals true
  definition before_cap.collateral_relative equals false
  definition before_cap.completed_age equals 40
  definition before_cap.cohabitation_years equals 0
  definition before_cap.home_retention_met equals true
  assertion before_cap.habitual_home_reduction = $122,606.46

  definition at_cap.habitual_home_value equals $123,844.92
  definition at_cap.home_direct_relative_or_spouse equals true
  definition at_cap.collateral_relative equals false
  definition at_cap.completed_age equals 40
  definition at_cap.cohabitation_years equals 0
  definition at_cap.home_retention_met equals true
  assertion at_cap.habitual_home_reduction = $122,606.47

  definition past_cap.habitual_home_value equals $123,844.93
  definition past_cap.home_direct_relative_or_spouse equals true
  definition past_cap.collateral_relative equals false
  definition past_cap.completed_age equals 40
  definition past_cap.cohabitation_years equals 0
  definition past_cap.home_retention_met equals true
  assertion past_cap.habitual_home_reduction = $122,606.47

  definition large.habitual_home_value equals $500,000.00
  definition large.home_direct_relative_or_spouse equals true
  definition large.collateral_relative equals false
  definition large.completed_age equals 40
  definition large.cohabitation_years equals 0
  definition large.home_retention_met equals true
  assertion large.habitual_home_reduction = $122,606.47
```

```catala
#[test]
declaration scope Test_W8AN02_Collaterals_Oracle:
  age_zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  age_64 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  age_65 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  age_66 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  apart scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  one_year scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  three_years scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  unrelated scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Collaterals_Oracle:
  definition age_zero.habitual_home_value equals $10,000.00
  definition age_zero.home_direct_relative_or_spouse equals false
  definition age_zero.collateral_relative equals true
  definition age_zero.completed_age equals 0
  definition age_zero.cohabitation_years equals 0
  definition age_zero.home_retention_met equals true
  assertion age_zero.habitual_home_reduction = $0.00

  definition age_64.habitual_home_value equals $10,000.00
  definition age_64.home_direct_relative_or_spouse equals false
  definition age_64.collateral_relative equals true
  definition age_64.completed_age equals 64
  definition age_64.cohabitation_years equals 2
  definition age_64.home_retention_met equals true
  assertion age_64.habitual_home_reduction = $0.00

  definition age_65.habitual_home_value equals $10,000.00
  definition age_65.home_direct_relative_or_spouse equals false
  definition age_65.collateral_relative equals true
  definition age_65.completed_age equals 65
  definition age_65.cohabitation_years equals 2
  definition age_65.home_retention_met equals true
  assertion age_65.habitual_home_reduction = $0.00

  definition age_66.habitual_home_value equals $10,000.00
  definition age_66.home_direct_relative_or_spouse equals false
  definition age_66.collateral_relative equals true
  definition age_66.completed_age equals 66
  definition age_66.cohabitation_years equals 2
  definition age_66.home_retention_met equals true
  assertion age_66.habitual_home_reduction = $9,900.00

  definition apart.habitual_home_value equals $10,000.00
  definition apart.home_direct_relative_or_spouse equals false
  definition apart.collateral_relative equals true
  definition apart.completed_age equals 66
  definition apart.cohabitation_years equals 0
  definition apart.home_retention_met equals true
  assertion apart.habitual_home_reduction = $0.00

  definition one_year.habitual_home_value equals $10,000.00
  definition one_year.home_direct_relative_or_spouse equals false
  definition one_year.collateral_relative equals true
  definition one_year.completed_age equals 66
  definition one_year.cohabitation_years equals 1
  definition one_year.home_retention_met equals true
  assertion one_year.habitual_home_reduction = $0.00

  definition three_years.habitual_home_value equals $10,000.00
  definition three_years.home_direct_relative_or_spouse equals false
  definition three_years.collateral_relative equals true
  definition three_years.completed_age equals 66
  definition three_years.cohabitation_years equals 3
  definition three_years.home_retention_met equals true
  assertion three_years.habitual_home_reduction = $9,900.00

  definition unrelated.habitual_home_value equals $10,000.00
  definition unrelated.home_direct_relative_or_spouse equals false
  definition unrelated.collateral_relative equals false
  definition unrelated.completed_age equals 70
  definition unrelated.cohabitation_years equals 3
  definition unrelated.home_retention_met equals true
  assertion unrelated.habitual_home_reduction = $0.00
```

Vivienda de 80.000 € y plazas conjuntas de 10.000 € cada una. La tercera queda fuera.
Ocupación inmediata o a los 11, 12 y 13 meses sin causa de excepción. A los 13 el
expediente no aporta valor de vivienda habitual.

```catala
#[test]
declaration scope Test_W8AN02_HabitualUse_Oracle:
  no_garage scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  one_garage scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  two_garages scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  three_garages scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  month_11 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  month_12 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  month_13 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_HabitualUse_Oracle:
  definition no_garage.habitual_home_value equals $80,000.00
  definition no_garage.home_direct_relative_or_spouse equals true
  definition no_garage.collateral_relative equals false
  definition no_garage.completed_age equals 40
  definition no_garage.cohabitation_years equals 0
  definition no_garage.home_retention_met equals true
  assertion no_garage.habitual_home_reduction = $79,200.00

  definition one_garage.habitual_home_value equals $90,000.00
  definition one_garage.home_direct_relative_or_spouse equals true
  definition one_garage.collateral_relative equals false
  definition one_garage.completed_age equals 40
  definition one_garage.cohabitation_years equals 0
  definition one_garage.home_retention_met equals true
  assertion one_garage.habitual_home_reduction = $89,100.00

  definition two_garages.habitual_home_value equals $100,000.00
  definition two_garages.home_direct_relative_or_spouse equals true
  definition two_garages.collateral_relative equals false
  definition two_garages.completed_age equals 40
  definition two_garages.cohabitation_years equals 0
  definition two_garages.home_retention_met equals true
  assertion two_garages.habitual_home_reduction = $99,000.00

  definition three_garages.habitual_home_value equals $100,000.00
  definition three_garages.home_direct_relative_or_spouse equals true
  definition three_garages.collateral_relative equals false
  definition three_garages.completed_age equals 40
  definition three_garages.cohabitation_years equals 0
  definition three_garages.home_retention_met equals true
  assertion three_garages.habitual_home_reduction = $99,000.00

  definition month_11.habitual_home_value equals $80,000.00
  definition month_11.home_direct_relative_or_spouse equals true
  definition month_11.collateral_relative equals false
  definition month_11.completed_age equals 40
  definition month_11.cohabitation_years equals 0
  definition month_11.home_retention_met equals true
  assertion month_11.habitual_home_reduction = $79,200.00

  definition month_12.habitual_home_value equals $80,000.00
  definition month_12.home_direct_relative_or_spouse equals true
  definition month_12.collateral_relative equals false
  definition month_12.completed_age equals 40
  definition month_12.cohabitation_years equals 0
  definition month_12.home_retention_met equals true
  assertion month_12.habitual_home_reduction = $79,200.00

  definition month_13.habitual_home_value equals $0.00
  definition month_13.home_direct_relative_or_spouse equals true
  definition month_13.collateral_relative equals false
  definition month_13.completed_age equals 40
  definition month_13.cohabitation_years equals 0
  definition month_13.home_retention_met equals true
  assertion month_13.habitual_home_reduction = $0.00
```

El expediente comunica la permanencia al transmitir en el acto, a los dos, tres o
cuatro años y la dispensa por fallecimiento.

```catala
#[test]
declaration scope Test_W8AN02_Retention_Oracle:
  early_sale scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  year_2 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  year_3 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  year_4 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome
  early_death scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceHome

scope Test_W8AN02_Retention_Oracle:
  definition early_sale.habitual_home_value equals $10,000.00
  definition early_sale.home_direct_relative_or_spouse equals true
  definition early_sale.collateral_relative equals false
  definition early_sale.completed_age equals 40
  definition early_sale.cohabitation_years equals 0
  definition early_sale.home_retention_met equals false
  assertion early_sale.habitual_home_reduction = $0.00

  definition year_2.habitual_home_value equals $10,000.00
  definition year_2.home_direct_relative_or_spouse equals true
  definition year_2.collateral_relative equals false
  definition year_2.completed_age equals 40
  definition year_2.cohabitation_years equals 0
  definition year_2.home_retention_met equals false
  assertion year_2.habitual_home_reduction = $0.00

  definition year_3.habitual_home_value equals $10,000.00
  definition year_3.home_direct_relative_or_spouse equals true
  definition year_3.collateral_relative equals false
  definition year_3.completed_age equals 40
  definition year_3.cohabitation_years equals 0
  definition year_3.home_retention_met equals true
  assertion year_3.habitual_home_reduction = $9,900.00

  definition year_4.habitual_home_value equals $10,000.00
  definition year_4.home_direct_relative_or_spouse equals true
  definition year_4.collateral_relative equals false
  definition year_4.completed_age equals 40
  definition year_4.cohabitation_years equals 0
  definition year_4.home_retention_met equals true
  assertion year_4.habitual_home_reduction = $9,900.00

  definition early_death.habitual_home_value equals $10,000.00
  definition early_death.home_direct_relative_or_spouse equals true
  definition early_death.collateral_relative equals false
  definition early_death.completed_age equals 40
  definition early_death.cohabitation_years equals 0
  definition early_death.home_retention_met equals true
  assertion early_death.habitual_home_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AN02_GroupII_Oracle:
  zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  below scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  equal scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  above scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_GroupII_Oracle:
  definition zero.taxable_base equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition zero.habitual_home_reduction equals $0.00
  definition zero.life_insurance_reduction equals $0.00
  definition zero.other_compatible_reductions equals $0.00
  assertion zero.relationship_reduction = $1,000,000.00
  assertion zero.disability_reduction = $0.00
  assertion zero.reduced_taxable_base = $0.00

  definition below.taxable_base equals $999,999.99
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition below.habitual_home_reduction equals $0.00
  definition below.life_insurance_reduction equals $0.00
  definition below.other_compatible_reductions equals $0.00
  assertion below.relationship_reduction = $1,000,000.00
  assertion below.disability_reduction = $0.00
  assertion below.reduced_taxable_base = $0.00

  definition equal.taxable_base equals $1,000,000.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition equal.habitual_home_reduction equals $0.00
  definition equal.life_insurance_reduction equals $0.00
  definition equal.other_compatible_reductions equals $0.00
  assertion equal.relationship_reduction = $1,000,000.00
  assertion equal.disability_reduction = $0.00
  assertion equal.reduced_taxable_base = $0.00

  definition above.taxable_base equals $1,000,000.01
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition above.habitual_home_reduction equals $0.00
  definition above.life_insurance_reduction equals $0.00
  definition above.other_compatible_reductions equals $0.00
  assertion above.relationship_reduction = $1,000,000.00
  assertion above.disability_reduction = $0.00
  assertion above.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8AN02_GroupIII_Oracle:
  zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  below scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  equal scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  above scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_GroupIII_Oracle:
  definition zero.taxable_base equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition zero.habitual_home_reduction equals $0.00
  definition zero.life_insurance_reduction equals $0.00
  definition zero.other_compatible_reductions equals $0.00
  assertion zero.relationship_reduction = $10,000.00
  assertion zero.disability_reduction = $0.00
  assertion zero.reduced_taxable_base = $0.00

  definition below.taxable_base equals $9,999.99
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition below.habitual_home_reduction equals $0.00
  definition below.life_insurance_reduction equals $0.00
  definition below.other_compatible_reductions equals $0.00
  assertion below.relationship_reduction = $10,000.00
  assertion below.disability_reduction = $0.00
  assertion below.reduced_taxable_base = $0.00

  definition equal.taxable_base equals $10,000.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition equal.habitual_home_reduction equals $0.00
  definition equal.life_insurance_reduction equals $0.00
  definition equal.other_compatible_reductions equals $0.00
  assertion equal.relationship_reduction = $10,000.00
  assertion equal.disability_reduction = $0.00
  assertion equal.reduced_taxable_base = $0.00

  definition above.taxable_base equals $10,000.01
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition above.habitual_home_reduction equals $0.00
  definition above.life_insurance_reduction equals $0.00
  definition above.other_compatible_reductions equals $0.00
  assertion above.relationship_reduction = $10,000.00
  assertion above.disability_reduction = $0.00
  assertion above.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8AN02_Moderate_Oracle:
  zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  below scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  equal scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  above scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Moderate_Oracle:
  definition zero.taxable_base equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition zero.habitual_home_reduction equals $0.00
  definition zero.life_insurance_reduction equals $0.00
  definition zero.other_compatible_reductions equals $0.00
  assertion zero.relationship_reduction = $0.00
  assertion zero.disability_reduction = $250,000.00
  assertion zero.reduced_taxable_base = $0.00

  definition below.taxable_base equals $249,999.99
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition below.habitual_home_reduction equals $0.00
  definition below.life_insurance_reduction equals $0.00
  definition below.other_compatible_reductions equals $0.00
  assertion below.relationship_reduction = $0.00
  assertion below.disability_reduction = $250,000.00
  assertion below.reduced_taxable_base = $0.00

  definition equal.taxable_base equals $250,000.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition equal.habitual_home_reduction equals $0.00
  definition equal.life_insurance_reduction equals $0.00
  definition equal.other_compatible_reductions equals $0.00
  assertion equal.relationship_reduction = $0.00
  assertion equal.disability_reduction = $250,000.00
  assertion equal.reduced_taxable_base = $0.00

  definition above.taxable_base equals $250,000.01
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition above.habitual_home_reduction equals $0.00
  definition above.life_insurance_reduction equals $0.00
  definition above.other_compatible_reductions equals $0.00
  assertion above.relationship_reduction = $0.00
  assertion above.disability_reduction = $250,000.00
  assertion above.reduced_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8AN02_Severe_Oracle:
  zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  below scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  equal scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  above scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Severe_Oracle:
  definition zero.taxable_base equals $0.00
  definition zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition zero.habitual_home_reduction equals $0.00
  definition zero.life_insurance_reduction equals $0.00
  definition zero.other_compatible_reductions equals $0.00
  assertion zero.relationship_reduction = $0.00
  assertion zero.disability_reduction = $500,000.00
  assertion zero.reduced_taxable_base = $0.00

  definition below.taxable_base equals $499,999.99
  definition below.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition below.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition below.habitual_home_reduction equals $0.00
  definition below.life_insurance_reduction equals $0.00
  definition below.other_compatible_reductions equals $0.00
  assertion below.relationship_reduction = $0.00
  assertion below.disability_reduction = $500,000.00
  assertion below.reduced_taxable_base = $0.00

  definition equal.taxable_base equals $500,000.00
  definition equal.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition equal.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition equal.habitual_home_reduction equals $0.00
  definition equal.life_insurance_reduction equals $0.00
  definition equal.other_compatible_reductions equals $0.00
  assertion equal.relationship_reduction = $0.00
  assertion equal.disability_reduction = $500,000.00
  assertion equal.reduced_taxable_base = $0.00

  definition above.taxable_base equals $500,000.01
  definition above.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition above.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition above.habitual_home_reduction equals $0.00
  definition above.life_insurance_reduction equals $0.00
  definition above.other_compatible_reductions equals $0.00
  assertion above.relationship_reduction = $0.00
  assertion above.disability_reduction = $500,000.00
  assertion above.reduced_taxable_base = $0.01
```

Grupo ya determinado a los 0, 20, 21 y 22 años. En el último caso se suman
1.000.000 + 500.000 + 9.900 + 9.000 + 10.000 sin duplicar el seguro.

```catala
#[test]
declaration scope Test_W8AN02_Personal_Oracle:
  negative_net scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  cent scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  age_zero scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  age_20 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  age_21 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  age_22 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  insurance scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Personal_Oracle:
  definition negative_net.taxable_base equals -$0.01
  definition negative_net.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition negative_net.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition negative_net.habitual_home_reduction equals $0.00
  definition negative_net.life_insurance_reduction equals $0.00
  definition negative_net.other_compatible_reductions equals $0.00
  assertion negative_net.relationship_reduction = $0.00
  assertion negative_net.disability_reduction = $0.00
  assertion negative_net.reduced_taxable_base = $0.00

  definition cent.taxable_base equals $0.01
  definition cent.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition cent.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition cent.habitual_home_reduction equals $0.00
  definition cent.life_insurance_reduction equals $0.00
  definition cent.other_compatible_reductions equals $0.00
  assertion cent.relationship_reduction = $0.00
  assertion cent.disability_reduction = $0.00
  assertion cent.reduced_taxable_base = $0.01

  definition age_zero.taxable_base equals $1,200,000.00
  definition age_zero.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition age_zero.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition age_zero.habitual_home_reduction equals $0.00
  definition age_zero.life_insurance_reduction equals $0.00
  definition age_zero.other_compatible_reductions equals $0.00
  assertion age_zero.relationship_reduction = $1,000,000.00
  assertion age_zero.disability_reduction = $0.00
  assertion age_zero.reduced_taxable_base = $200,000.00

  definition age_20.taxable_base equals $1,200,000.00
  definition age_20.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition age_20.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition age_20.habitual_home_reduction equals $0.00
  definition age_20.life_insurance_reduction equals $0.00
  definition age_20.other_compatible_reductions equals $0.00
  assertion age_20.relationship_reduction = $1,000,000.00
  assertion age_20.disability_reduction = $0.00
  assertion age_20.reduced_taxable_base = $200,000.00

  definition age_21.taxable_base equals $1,200,000.00
  definition age_21.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition age_21.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition age_21.habitual_home_reduction equals $0.00
  definition age_21.life_insurance_reduction equals $0.00
  definition age_21.other_compatible_reductions equals $0.00
  assertion age_21.relationship_reduction = $1,000,000.00
  assertion age_21.disability_reduction = $0.00
  assertion age_21.reduced_taxable_base = $200,000.00

  definition age_22.taxable_base equals $1,200,000.00
  definition age_22.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition age_22.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition age_22.habitual_home_reduction equals $0.00
  definition age_22.life_insurance_reduction equals $0.00
  definition age_22.other_compatible_reductions equals $0.00
  assertion age_22.relationship_reduction = $1,000,000.00
  assertion age_22.disability_reduction = $0.00
  assertion age_22.reduced_taxable_base = $200,000.00

  definition insurance.taxable_base equals $1,600,000.00
  definition insurance.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition insurance.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition insurance.habitual_home_reduction equals $9,900.00
  definition insurance.life_insurance_reduction equals $9,000.00
  definition insurance.other_compatible_reductions equals $10,000.00
  assertion insurance.relationship_reduction = $1,000,000.00
  assertion insurance.disability_reduction = $500,000.00
  assertion insurance.reduced_taxable_base = $71,100.00
```

Bandas acreditadas a ambos lados del 33 % y del 65 %, pensión asimilada e
incapacidad judicial anterior a la ley. El grupo III conserva sus 10.000 €.

```catala
#[test]
declaration scope Test_W8AN02_Disability_Oracle:
  degree_0 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  degree_32 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  degree_33 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  degree_34 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  degree_64 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  degree_65 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  degree_66 scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  pension scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase
  judicial scope Isd_andalucia_inheritance_personal.IsdAndaluciaInheritanceBase

scope Test_W8AN02_Disability_Oracle:
  definition degree_0.taxable_base equals $800,000.00
  definition degree_0.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_0.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition degree_0.habitual_home_reduction equals $0.00
  definition degree_0.life_insurance_reduction equals $0.00
  definition degree_0.other_compatible_reductions equals $0.00
  assertion degree_0.relationship_reduction = $10,000.00
  assertion degree_0.disability_reduction = $0.00
  assertion degree_0.reduced_taxable_base = $790,000.00

  definition degree_32.taxable_base equals $800,000.00
  definition degree_32.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_32.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.None
  definition degree_32.habitual_home_reduction equals $0.00
  definition degree_32.life_insurance_reduction equals $0.00
  definition degree_32.other_compatible_reductions equals $0.00
  assertion degree_32.relationship_reduction = $10,000.00
  assertion degree_32.disability_reduction = $0.00
  assertion degree_32.reduced_taxable_base = $790,000.00

  definition degree_33.taxable_base equals $800,000.00
  definition degree_33.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_33.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_33.habitual_home_reduction equals $0.00
  definition degree_33.life_insurance_reduction equals $0.00
  definition degree_33.other_compatible_reductions equals $0.00
  assertion degree_33.relationship_reduction = $10,000.00
  assertion degree_33.disability_reduction = $250,000.00
  assertion degree_33.reduced_taxable_base = $540,000.00

  definition degree_34.taxable_base equals $800,000.00
  definition degree_34.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_34.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_34.habitual_home_reduction equals $0.00
  definition degree_34.life_insurance_reduction equals $0.00
  definition degree_34.other_compatible_reductions equals $0.00
  assertion degree_34.relationship_reduction = $10,000.00
  assertion degree_34.disability_reduction = $250,000.00
  assertion degree_34.reduced_taxable_base = $540,000.00

  definition degree_64.taxable_base equals $800,000.00
  definition degree_64.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_64.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition degree_64.habitual_home_reduction equals $0.00
  definition degree_64.life_insurance_reduction equals $0.00
  definition degree_64.other_compatible_reductions equals $0.00
  assertion degree_64.relationship_reduction = $10,000.00
  assertion degree_64.disability_reduction = $250,000.00
  assertion degree_64.reduced_taxable_base = $540,000.00

  definition degree_65.taxable_base equals $800,000.00
  definition degree_65.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_65.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition degree_65.habitual_home_reduction equals $0.00
  definition degree_65.life_insurance_reduction equals $0.00
  definition degree_65.other_compatible_reductions equals $0.00
  assertion degree_65.relationship_reduction = $10,000.00
  assertion degree_65.disability_reduction = $500,000.00
  assertion degree_65.reduced_taxable_base = $290,000.00

  definition degree_66.taxable_base equals $800,000.00
  definition degree_66.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition degree_66.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition degree_66.habitual_home_reduction equals $0.00
  definition degree_66.life_insurance_reduction equals $0.00
  definition degree_66.other_compatible_reductions equals $0.00
  assertion degree_66.relationship_reduction = $10,000.00
  assertion degree_66.disability_reduction = $500,000.00
  assertion degree_66.reduced_taxable_base = $290,000.00

  definition pension.taxable_base equals $800,000.00
  definition pension.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition pension.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.Between33And65
  definition pension.habitual_home_reduction equals $0.00
  definition pension.life_insurance_reduction equals $0.00
  definition pension.other_compatible_reductions equals $0.00
  assertion pension.relationship_reduction = $10,000.00
  assertion pension.disability_reduction = $250,000.00
  assertion pension.reduced_taxable_base = $540,000.00

  definition judicial.taxable_base equals $800,000.00
  definition judicial.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition judicial.taxpayer_disability_level equals Fiscal_types.DisabilityLevel.AtLeast65
  definition judicial.habitual_home_reduction equals $0.00
  definition judicial.life_insurance_reduction equals $0.00
  definition judicial.other_compatible_reductions equals $0.00
  assertion judicial.relationship_reduction = $10,000.00
  assertion judicial.disability_reduction = $500,000.00
  assertion judicial.reduced_taxable_base = $290,000.00
```
