> Using Isd_asturias_inheritance_farm

# W8-AS-04 · ISD 2026 · Principado de Asturias · Sucesiones · explotación agraria

Oracle independiente. BOE-A-2015-945, 18 bis. ADR 083 §§1, 2 y 4.

El 99 % exige más de dos años de actividad y admite colaterales consanguíneos hasta tercer grado. En la explotación se comprueba la condición profesional del causante o su cónyuge y en los elementos se exige titularidad profesional del adquirente o su cónyuge.

## Artículo 18 bis · explotación, elementos y usufructo

```catala
#[test]
declaration scope Test_W8AS04_Zero_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Zero_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $0.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_Cent_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Cent_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $0.01
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS04_NegativeAsset_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_NegativeAsset_Oracle:
  # ADR 083 §2. El llamador rechaza el activo negativo antes de sumar el lote.
  # La reducción sobre la única partida válida redondea a un céntimo.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals Money.sum of (list of x among [-$0.01; $0.01] such that x >= $0.00)
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.01
```

```catala
#[test]
declaration scope Test_W8AS04_ActivityShort_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_ActivityShort_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-07-01|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_ActivityEqual_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_ActivityEqual_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-30|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_ActivityLonger_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_ActivityLonger_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_LeapDayBefore_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_LeapDayBefore_Oracle:
  # El aniversario del 29 de febrero de 2024 se ajusta al 28 de febrero de 2026.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-02-27|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_LeapDayAt_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_LeapDayAt_Oracle:
  # El aniversario del 29 de febrero de 2024 se ajusta al 28 de febrero de 2026.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-02-28|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_LeapDayAfter_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_LeapDayAfter_Oracle:
  # El aniversario del 29 de febrero de 2024 se ajusta al 28 de febrero de 2026.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-02-29|
  definition result.accrual_date equals |2026-03-01|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_Degree2_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Degree2_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 2
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_Degree3_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Degree3_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_Degree4_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Degree4_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 4
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_Direct_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Direct_Oracle:
  definition result.spouse_or_direct_relative equals true
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 0
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_NotBlood_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_NotBlood_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_WrongFarmer_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_WrongFarmer_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals false
  definition result.recipient_or_spouse_professional_holder equals true
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_Elements_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Elements_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals false
  definition result.deceased_or_spouse_farmer equals false
  definition result.recipient_or_spouse_professional_holder equals true
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_ElementsNoHolder_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_ElementsNoHolder_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals false
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_Usufruct_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Usufruct_Oracle:
  # Usufructo de explotación valorado en 1.234,57 × 99 % = 1.222,2243.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $1,234.57
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $1,222.22
```

```catala
#[test]
declaration scope Test_W8AS04_MissingFarmInAsturias_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_MissingFarmInAsturias_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals false
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_MissingDomicileKeptFiveYears_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_MissingDomicileKeptFiveYears_Oracle:
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals false
  definition result.retention_without_impairment equals true
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_RetentionBefore_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_RetentionBefore_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals |2031-06-29| >= |2031-06-30|
  assertion result.farm_reduction = $0.00
```

```catala
#[test]
declaration scope Test_W8AS04_RetentionAt_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_RetentionAt_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals |2031-06-30| >= |2031-06-30|
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_RetentionAfter_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_RetentionAfter_Oracle:
  # El llamador acredita la permanencia desde el 30 de junio de 2026.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals |2031-07-01| >= |2031-06-30|
  assertion result.farm_reduction = $9,900.00
```

```catala
#[test]
declaration scope Test_W8AS04_Death_Oracle:
  output result scope Isd_asturias_inheritance_farm.IsdAsturiasInheritanceFarm

scope Test_W8AS04_Death_Oracle:
  # Fallecimiento anterior al quinto aniversario, sin merma y con domicilio conservado.
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.farm_value equals $10,000.00
  definition result.farm_in_asturias equals true
  definition result.whole_farm equals true
  definition result.deceased_or_spouse_farmer equals true
  definition result.recipient_or_spouse_professional_holder equals false
  definition result.activity_start equals |2024-06-29|
  definition result.accrual_date equals |2026-06-30|
  definition result.domicile_kept_five_years equals true
  definition result.retention_without_impairment equals |2029-05-01| < |2031-06-30|
  assertion result.farm_reduction = $9,900.00
```
