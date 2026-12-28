> Using Isd_inheritance_taxable_base

# W7-SUC-01 · Caudal y porción individual

Oracle ciego. ADR 079 y ADR 003 §3.d. Contrato congelado
`407ea5da9274cf6bb6e2f1495f2fbe9592db361b9f3913d6e2eb689827505d33`.

- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:192-204`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:232-252`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:256-274`
- `sources/isd_29_1987/2026/BOE-A-1987-28141.md:276-278`
- `sources/isd_29_1987/2026/BOE-A-1991-27678.md:427-435`

## Signo y reparto

En la última prueba, (0,17 + 0,0051) × 0,25 = 0,043775. Redondear el caudal a 0,18 antes de multiplicar daría 0,045.

```catala
#[test]
declaration scope Test_W7SUC01_Empty_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_Empty_Oracle:
  definition result.gross_estate equals $0.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $0.00
  assertion result.taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W7SUC01_Deficit_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_Deficit_Oracle:
  definition result.gross_estate equals $0.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.01
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = -$0.01
  assertion result.taxable_base = -$0.01
```

```catala
#[test]
declaration scope Test_W7SUC01_Cent_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_Cent_Oracle:
  definition result.gross_estate equals $0.01
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $0.01
  assertion result.taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W7SUC01_DebtExceedsEstate_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_DebtExceedsEstate_Oracle:
  definition result.gross_estate equals $100.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $150.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $10.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = -$50.00
  assertion result.taxable_base = -$15.00
```

```catala
#[test]
declaration scope Test_W7SUC01_ZeroShare_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_ZeroShare_Oracle:
  definition result.gross_estate equals $100.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.0
  definition result.individual_additions equals $50.00
  definition result.accumulated_life_insurance equals $120.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $100.00
  assertion result.taxable_base = $170.00
```

```catala
#[test]
declaration scope Test_W7SUC01_AlmostWhole_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_AlmostWhole_Oracle:
  definition result.gross_estate equals $100.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.9999
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $100.00
  assertion result.taxable_base = $99.99
```

```catala
#[test]
declaration scope Test_W7SUC01_ExactShare_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_ExactShare_Oracle:
  definition result.gross_estate equals $0.17
  definition result.household_effects_basis equals $0.17
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.25
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.01
  assertion result.net_estate = $0.18
  assertion result.taxable_base = $0.04
```

## Presunción, prueba y entrega al supérstite

Sobre 10.000 de los 30.000 inventariados, la referencia es 300. Los importes de seguro y las adiciones se prueban por separado.

```catala
#[test]
declaration scope Test_W7SUC01_DeclaredBelow_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_DeclaredBelow_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Present content $299.99
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $300.00
  assertion result.net_estate = $30,300.00
  assertion result.taxable_base = $30,300.00
```

```catala
#[test]
declaration scope Test_W7SUC01_SpouseBelow_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_SpouseBelow_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content $5,000.00
  definition result.proven_spouse_allocation equals Present content $299.99
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.01
  assertion result.net_estate = $30,000.01
  assertion result.taxable_base = $30,000.01
```

```catala
#[test]
declaration scope Test_W7SUC01_DeclaredAt_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_DeclaredAt_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Present content $300.00
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $300.00
  assertion result.net_estate = $30,300.00
  assertion result.taxable_base = $30,300.00
```

```catala
#[test]
declaration scope Test_W7SUC01_SpouseAt_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_SpouseAt_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content $5,000.00
  definition result.proven_spouse_allocation equals Present content $300.00
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $30,000.00
  assertion result.taxable_base = $30,000.00
```

```catala
#[test]
declaration scope Test_W7SUC01_DeclaredAbove_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_DeclaredAbove_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Present content $300.01
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $300.01
  assertion result.net_estate = $30,300.01
  assertion result.taxable_base = $30,300.01
```

```catala
#[test]
declaration scope Test_W7SUC01_SpouseAbove_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_SpouseAbove_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content $5,000.00
  definition result.proven_spouse_allocation equals Present content $300.01
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $30,000.00
  assertion result.taxable_base = $30,000.00
```

```catala
#[test]
declaration scope Test_W7SUC01_ProvenAbsent_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_ProvenAbsent_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Present content $0.00
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $30,000.00
  assertion result.taxable_base = $30,000.00
```

```catala
#[test]
declaration scope Test_W7SUC01_ProvenLower_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_ProvenLower_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Present content $110.00
  definition result.proven_household_effects equals Present content $110.00
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $110.00
  assertion result.net_estate = $30,110.00
  assertion result.taxable_base = $30,110.00
```

```catala
#[test]
declaration scope Test_W7SUC01_CadastralAllocation_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_CadastralAllocation_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content $5,000.00
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $150.00
  assertion result.net_estate = $30,150.00
  assertion result.taxable_base = $30,150.00
```

```catala
#[test]
declaration scope Test_W7SUC01_HigherAllocation_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_HigherAllocation_Oracle:
  definition result.gross_estate equals $30,000.00
  definition result.household_effects_basis equals $10,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content $5,000.00
  definition result.proven_spouse_allocation equals Present content $200.00
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $100.00
  assertion result.net_estate = $30,100.00
  assertion result.taxable_base = $30,100.00
```

```catala
#[test]
declaration scope Test_W7SUC01_BothFractions_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_BothFractions_Oracle:
  definition result.gross_estate equals $100.17
  definition result.household_effects_basis equals $100.17
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Present content $0.16
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $3.00
  assertion result.net_estate = $103.17
  assertion result.taxable_base = $103.17
```

## Fracción de la masa y seguro

Para un caudal neto de 10.000, la participación del 2,99 %, 3 % o 3,01 % cambia la porción en un euro por paso. El seguro se suma íntegro a cada porción.

```catala
#[test]
declaration scope Test_W7SUC01_Share299_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_Share299_Oracle:
  definition result.gross_estate equals $10,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.0299
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $100.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $10,000.00
  assertion result.taxable_base = $399.00
```

```catala
#[test]
declaration scope Test_W7SUC01_Share300_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_Share300_Oracle:
  definition result.gross_estate equals $10,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.03
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $100.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $10,000.00
  assertion result.taxable_base = $400.00
```

```catala
#[test]
declaration scope Test_W7SUC01_Share301_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_Share301_Oracle:
  definition result.gross_estate equals $10,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.0301
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $100.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $10,000.00
  assertion result.taxable_base = $401.00
```

## Partidas calificadas antes de la llamada

Los plazos de 1, 3 y 4 años del art. 11 se reflejan en las adiciones que entrega el llamador. La interfaz solo recibe importes. La sustitución acreditada ya figura en inventario. En la deuda garantizada se computan 200 una sola vez. En el último caso, (10.000 + 150 + 700 − 100 − 200 − 50) × 0,25 + 80 + 20 = 2.725.

```catala
#[test]
declaration scope Test_W7SUC01_PendingOpposition_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_PendingOpposition_Oracle:
  definition result.gross_estate equals $1,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,000.00
  assertion result.taxable_base = $500.00
```

```catala
#[test]
declaration scope Test_W7SUC01_EquivalentReplacement_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_EquivalentReplacement_Oracle:
  definition result.gross_estate equals $1,200.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,200.00
  assertion result.taxable_base = $600.00
```

```catala
#[test]
declaration scope Test_W7SUC01_WithinOneYear_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_WithinOneYear_Oracle:
  definition result.gross_estate equals $1,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $200.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,200.00
  assertion result.taxable_base = $600.00
```

```catala
#[test]
declaration scope Test_W7SUC01_SplitTitleWithinThreeYears_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_SplitTitleWithinThreeYears_Oracle:
  definition result.gross_estate equals $1,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $200.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,000.00
  assertion result.taxable_base = $700.00
```

```catala
#[test]
declaration scope Test_W7SUC01_LifeRightWithinFourYears_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_LifeRightWithinFourYears_Oracle:
  definition result.gross_estate equals $1,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $300.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,000.00
  assertion result.taxable_base = $800.00
```

```catala
#[test]
declaration scope Test_W7SUC01_PendingEndorsement_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_PendingEndorsement_Oracle:
  definition result.gross_estate equals $1,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $50.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,000.00
  assertion result.taxable_base = $550.00
```

```catala
#[test]
declaration scope Test_W7SUC01_SecuredDebt_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_SecuredDebt_Oracle:
  definition result.gross_estate equals $1,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $200.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.5
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $800.00
  assertion result.taxable_base = $400.00
```

```catala
#[test]
declaration scope Test_W7SUC01_ExcludedCreditor_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_ExcludedCreditor_Oracle:
  definition result.gross_estate equals $1,200.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.25
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $1,200.00
  assertion result.taxable_base = $300.00
```

```catala
#[test]
declaration scope Test_W7SUC01_DisproportionateFuneral_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_DisproportionateFuneral_Oracle:
  definition result.gross_estate equals $800.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 0.25
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $800.00
  assertion result.taxable_base = $200.00
```

```catala
#[test]
declaration scope Test_W7SUC01_PresentAgreement_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_PresentAgreement_Oracle:
  definition result.gross_estate equals $5,000.00
  definition result.household_effects_basis equals $0.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $0.00
  definition result.deductible_charges equals $0.00
  definition result.deductible_debts equals $0.00
  definition result.deductible_expenses equals $0.00
  definition result.inheritance_share equals 1.0
  definition result.individual_additions equals $0.00
  definition result.accumulated_life_insurance equals $0.00
  assertion result.household_effects = $0.00
  assertion result.net_estate = $5,000.00
  assertion result.taxable_base = $5,000.00
```

```catala
#[test]
declaration scope Test_W7SUC01_SeparateInsurance_Oracle:
  output result scope Isd_inheritance_taxable_base.IsdInheritanceTaxableBase

scope Test_W7SUC01_SeparateInsurance_Oracle:
  definition result.gross_estate equals $10,000.00
  definition result.household_effects_basis equals $5,000.00
  definition result.declared_household_effects equals Absent
  definition result.proven_household_effects equals Absent
  definition result.surviving_spouse_home_cadastral_value equals Absent
  definition result.proven_spouse_allocation equals Absent
  definition result.common_additions equals $700.00
  definition result.deductible_charges equals $100.00
  definition result.deductible_debts equals $200.00
  definition result.deductible_expenses equals $50.00
  definition result.inheritance_share equals 0.25
  definition result.individual_additions equals $80.00
  definition result.accumulated_life_insurance equals $20.00
  assertion result.household_effects = $150.00
  assertion result.net_estate = $10,500.00
  assertion result.taxable_base = $2,725.00
```
