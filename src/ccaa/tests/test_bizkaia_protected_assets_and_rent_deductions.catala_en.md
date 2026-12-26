# Tests Coder — W2-BI-22

Umbrales: 30 %, $3,000.00, 20 %, 35 %, $1,600.00, $2,800.00, $68,000.00, 36 años. Clases: negative_money.


> Using Bizkaia_protected_assets_and_rent_deductions
> Using Fiscal_types

## Artículo 85 — aportaciones a patrimonio protegido

```catala
#[test]
declaration scope Test_W2BI22_85_Aportacion_0_00:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_85_Aportacion_0_00:
  definition result.contributions_to_protected_assets equals $0.00
  # Art. 85.1: 30 % con máximo de 3.000 euros; el coste negativo se acota en cero.
  assertion result.protected_assets_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_85_Aportacion_9999_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_85_Aportacion_9999_99:
  definition result.contributions_to_protected_assets equals $9,999.99
  # Art. 85.1: 30 % con máximo de 3.000 euros; el coste negativo se acota en cero.
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_85_Aportacion_10000_00:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_85_Aportacion_10000_00:
  definition result.contributions_to_protected_assets equals $10,000.00
  # Art. 85.1: 30 % con máximo de 3.000 euros; el coste negativo se acota en cero.
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_85_Aportacion_10000_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_85_Aportacion_10000_01:
  definition result.contributions_to_protected_assets equals $10,000.01
  # Art. 85.1: 30 % con máximo de 3.000 euros; el coste negativo se acota en cero.
  assertion result.protected_assets_deduction = $3,000.00
```

```catala
#[test]
declaration scope Test_W2BI22_85_Aportacion_menos1_00:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaProtectedAssetsDeduction
scope Test_W2BI22_85_Aportacion_menos1_00:
  definition result.contributions_to_protected_assets equals -$1.00
  # Art. 85.1: 30 % con máximo de 3.000 euros; el coste negativo se acota en cero.
  assertion result.protected_assets_deduction = $0.00
```

## Artículo 86 — alquiler de vivienda habitual

```catala
#[test]
declaration scope Test_W2BI22_86_Tope_1600_7999_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Tope_1600_7999_99:
  definition result.amounts_paid_for_rent equals $7,999.99
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.1: 20 % de las cantidades, con máximo anual de 1.600 euros.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Tope_1600_8000_00:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Tope_1600_8000_00:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.1: 20 % de las cantidades, con máximo anual de 1.600 euros.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Tope_1600_8000_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Tope_1600_8000_01:
  definition result.amounts_paid_for_rent equals $8,000.01
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.1: 20 % de las cantidades, con máximo anual de 1.600 euros.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Edad_35:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Edad_35:
  definition result.amounts_paid_for_rent equals $10,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 35
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.2.c): el porcentaje aumentado corresponde a edad inferior a 36 años.
  assertion result.rent_deduction = $2,800.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Edad_36:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Edad_36:
  definition result.amounts_paid_for_rent equals $10,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 36
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.2.c): el porcentaje aumentado corresponde a edad inferior a 36 años.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Edad_37:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Edad_37:
  definition result.amounts_paid_for_rent equals $10,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 37
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.2.c): el porcentaje aumentado corresponde a edad inferior a 36 años.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Prorrata_34_99pct:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Prorrata_34_99pct:
  definition result.amounts_paid_for_rent equals $10,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 34.99%
  # Art. 86.6: la proporción judicial se aplica a la cantidad antes de calcular la deducción.
  assertion result.rent_deduction = $1,224.65
```

```catala
#[test]
declaration scope Test_W2BI22_86_Prorrata_35pct:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Prorrata_35pct:
  definition result.amounts_paid_for_rent equals $10,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 35%
  # Art. 86.6: la proporción judicial se aplica a la cantidad antes de calcular la deducción.
  assertion result.rent_deduction = $1,225.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Prorrata_35_01pct:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Prorrata_35_01pct:
  definition result.amounts_paid_for_rent equals $10,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals true
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 35.01%
  # Art. 86.6: la proporción judicial se aplica a la cantidad antes de calcular la deducción.
  assertion result.rent_deduction = $1,225.35
```

```catala
#[test]
declaration scope Test_W2BI22_86_Base_67999_99:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Base_67999_99:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $67,999.99
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.8: suma de bases liquidables no superior a 68.000 euros.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Base_68000_00:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Base_68000_00:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.00
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.8: suma de bases liquidables no superior a 68.000 euros.
  assertion result.rent_deduction = $1,600.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Base_68000_01:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Base_68000_01:
  definition result.amounts_paid_for_rent equals $8,000.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $68,000.01
  definition result.savings_taxable_base equals $0.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.8: suma de bases liquidables no superior a 68.000 euros.
  assertion result.rent_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2BI22_86_Dinero_Negativo:
  output result scope Bizkaia_protected_assets_and_rent_deductions.BizkaiaPrimaryResidenceRentDeduction
scope Test_W2BI22_86_Dinero_Negativo:
  definition result.amounts_paid_for_rent equals -$1.00
  definition result.exempt_subsidies_for_rent equals $0.00
  definition result.belongs_to_an_increased_percentage_collective equals false
  definition result.taxpayer_age equals 40
  definition result.disability_level equals None
  definition result.general_taxable_base equals $20,000.00
  definition result.savings_taxable_base equals $10,000.00
  definition result.judicially_shared_proration_coefficient equals 100%
  # Art. 86.3 y ADR 003 §4.1: base negativa acotada a cero.
  assertion result.rent_deduction = $0.00
```

