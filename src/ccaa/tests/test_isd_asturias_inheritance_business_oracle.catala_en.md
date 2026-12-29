> Using Isd_asturias_inheritance_business

# W8-AS-03 · ISD 2026 · Principado de Asturias · Sucesiones · empresa familiar o sin parentesco

Oracle independiente. BOE-A-2015-945, 18, 18 ter. ADR 083 §§1, 2 y 4.

En cuarto grado sin descendientes ni adoptados, el 99 % sustituye al 4 % y la conservación se amplía a diez años. La vía laboral al 95 % exige diez años de servicio y cinco de gestión.

## Artículo 18 · reducción propia sobre el valor familiar

```catala
#[test]
declaration scope Test_W8AS03_Zero_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Zero_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $0.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_Cent_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Cent_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $0.01
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_NegativeAsset_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_NegativeAsset_Oracle:
  # ADR 083 §2. El llamador rechaza el activo negativo antes de sumar el lote.
  # La reducción sobre la única partida válida redondea a un céntimo.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals Money.sum of (list of x among [-$0.01; $0.13] such that x >= $0.00)
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS03_Direct_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Direct_Oracle:
  # El 4 % se calcula sobre 10.000 aunque ya se haya aplicado la reducción estatal.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_Degree3_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Degree3_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_Degree4_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Degree4_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_Degree5_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Degree5_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 5
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_Affinity_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_Affinity_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_MissingLocalBusiness_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_MissingLocalBusiness_Oracle:
  definition result.local_business equals false
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_MissingWealthTaxExemption_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_MissingWealthTaxExemption_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals false
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_MissingDomicileKeptFiveYears_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_MissingDomicileKeptFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_MissingNoSubstantialLoss_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_MissingNoSubstantialLoss_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_RetentionBefore_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_RetentionBefore_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2031-06-29| >= |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_RetentionAt_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_RetentionAt_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2031-06-30| >= |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_RetentionAfter_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_RetentionAfter_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2031-07-01| >= |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_FamilyDeath_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_FamilyDeath_Oracle:
  # El adquirente fallece antes del quinto aniversario. Se mantiene el domicilio.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals |2029-05-01| < |2031-06-30|
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_TenYearsBefore_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_TenYearsBefore_Oracle:
  # Art. 18.4. Transmisión el 30 de junio de 2026. Solo la letra d) pasa a diez años.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals |2036-06-29| >= |2036-06-30|
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_TenYearsAt_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_TenYearsAt_Oracle:
  # Art. 18.4. Transmisión el 30 de junio de 2026. Solo la letra d) pasa a diez años.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals |2036-06-30| >= |2036-06-30|
  assertion result.regional_business_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS03_TenYearsAfter_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_TenYearsAfter_Oracle:
  # Art. 18.4. Transmisión el 30 de junio de 2026. Solo la letra d) pasa a diez años.
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals |2036-07-01| >= |2036-06-30|
  assertion result.regional_business_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS03_ThirdWithoutDescendants_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_ThirdWithoutDescendants_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_FourthWithDescendants_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_FourthWithDescendants_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals true
  assertion result.regional_business_reduction = $400.00
```

```catala
#[test]
declaration scope Test_W8AS03_FifthWithoutDescendants_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_FifthWithoutDescendants_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 5
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_FourthDomicileLost_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_FourthDomicileLost_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals true
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_FourthImpaired_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope Test_W8AS03_FourthImpaired_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals true
  definition result.retention_met_ten_years equals true
  assertion result.regional_business_reduction = $0.00
```

## Artículo 18 ter · adquisición por persona sin parentesco

```catala
#[test]
declaration scope Test_W8AS03_Service0_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Service0_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 0
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_Service9_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Service9_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 9
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_Service10_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Service10_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS03_Service11_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Service11_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 11
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS03_Management0_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Management0_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 0
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_Management4_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Management4_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 4
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_Management5_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Management5_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS03_Management6_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_Management6_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 6
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $9,500.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeCent_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeCent_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $0.01
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeZero_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeZero_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $0.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutLocalBusiness_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutLocalBusiness_Oracle:
  definition result.local_business equals false
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutWealthTaxExemption_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutWealthTaxExemption_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals false
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutDomicileKeptFiveYears_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutDomicileKeptFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutNoSubstantialLoss_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutNoSubstantialLoss_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutUnrelated_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutUnrelated_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals false
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutCurrentServiceContract_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutCurrentServiceContract_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals false
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutManagementDutiesProven_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutManagementDutiesProven_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals false
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutEffectiveNonPassiveActivity_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutEffectiveNonPassiveActivity_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals false
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutStaffRetainedFiveYears_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutStaffRetainedFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals false
  definition result.retention_met_five_years equals true
  assertion result.employee_business_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS03_EmployeeWithoutRetentionMetFiveYears_Oracle:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope Test_W8AS03_EmployeeWithoutRetentionMetFiveYears_Oracle:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.business_value equals $10,000.00
  definition result.unrelated equals true
  definition result.current_service_contract equals true
  definition result.service_years equals 10
  definition result.management_duties_proven equals true
  definition result.management_years equals 5
  definition result.effective_non_passive_activity equals true
  definition result.staff_retained_five_years equals true
  definition result.retention_met_five_years equals false
  assertion result.employee_business_reduction = $0.00
```
