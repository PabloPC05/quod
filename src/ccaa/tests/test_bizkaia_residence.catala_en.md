> Using Bizkaia_residence
> Using Fiscal_types

# Tests de frontera — `Bizkaia_residence` (W2-BI-01)

Umbrales comprobados: 183 días y más de la mitad de la base imponible del País Vasco.

```catala
#[test]
declaration scope Test_BI_Residence_SpainDays_0:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_SpainDays_0:
  definition result.days_in_spain equals 0
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```

```catala
#[test]
declaration scope Test_BI_Residence_SpainDays_1:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_SpainDays_1:
  definition result.days_in_spain equals 182
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```

```catala
#[test]
declaration scope Test_BI_Residence_SpainDays_2:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_SpainDays_2:
  definition result.days_in_spain equals 183
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = true
```

```catala
#[test]
declaration scope Test_BI_Residence_SpainDays_3:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_SpainDays_3:
  definition result.days_in_spain equals 184
  definition result.days_in_basque_country equals 0
  definition result.days_in_bizkaia equals 0
  definition result.days_in_alava equals 0
  definition result.days_in_gipuzkoa equals 0
  definition result.core_of_interests_in_bizkaia equals true
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals false
  assertion result.has_habitual_residence_in_bizkaia = false
```

```catala
#[test]
declaration scope Test_BI_Residence_TaxBase_0:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_TaxBase_0:
  definition result.days_in_spain equals 365
  definition result.days_in_basque_country equals 100
  definition result.days_in_bizkaia equals 30
  definition result.days_in_alava equals 35
  definition result.days_in_gipuzkoa equals 35
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 0.0
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals true
  assertion result.residence_rule_applied = 3
```

```catala
#[test]
declaration scope Test_BI_Residence_TaxBase_1:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_TaxBase_1:
  definition result.days_in_spain equals 365
  definition result.days_in_basque_country equals 100
  definition result.days_in_bizkaia equals 30
  definition result.days_in_alava equals 35
  definition result.days_in_gipuzkoa equals 35
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 0.4999
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals true
  assertion result.residence_rule_applied = 3
```

```catala
#[test]
declaration scope Test_BI_Residence_TaxBase_2:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_TaxBase_2:
  definition result.days_in_spain equals 365
  definition result.days_in_basque_country equals 100
  definition result.days_in_bizkaia equals 30
  definition result.days_in_alava equals 35
  definition result.days_in_gipuzkoa equals 35
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 0.5
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals true
  assertion result.residence_rule_applied = 3
```

```catala
#[test]
declaration scope Test_BI_Residence_TaxBase_3:
  output result scope Bizkaia_residence.BizkaiaResidence

scope Test_BI_Residence_TaxBase_3:
  definition result.days_in_spain equals 365
  definition result.days_in_basque_country equals 100
  definition result.days_in_bizkaia equals 30
  definition result.days_in_alava equals 35
  definition result.days_in_gipuzkoa equals 35
  definition result.core_of_interests_in_bizkaia equals false
  definition result.share_of_tax_base_in_bizkaia equals 0.5001
  definition result.share_of_tax_base_in_alava equals 0.0
  definition result.share_of_tax_base_in_gipuzkoa equals 0.0
  definition result.last_declared_residence_in_bizkaia equals true
  assertion result.residence_rule_applied = 2
```
