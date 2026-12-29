> Using Isd_la_rioja_inheritance_credit
> Using Isd_state_tariff_and_tax

# W8-LR-04 · ISD 2026 · La Rioja · Sucesiones · fundaciones y convivientes

La opción fundacional se prueba también fuera de los grupos I y II, con crédito separado por insuficiencia. El 99 % por vínculo o convivencia se aplica una sola vez sobre el saldo tras ambas deducciones.

## Artículo 30 LISD · Acumulación de bases liquidables

Para el devengo de 30 de junio de 2026 el expediente aporta el agregado computable. La operación del 29 de junio de 2022 queda fuera, la del 30 de junio y la del 1 de julio entran.

```catala
#[test]
declaration scope Test_W8LR04_AccumulationZero_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationZero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.00
```

```catala
#[test]
declaration scope Test_W8LR04_AccumulationCent_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationCent_Oracle:
  definition result.reduced_taxable_base equals $0.01
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $0.01
```

```catala
#[test]
declaration scope Test_W8LR04_AccumulationPreviousOnly_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationPreviousOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.accumulated_previous_taxable_bases equals $3,000.00
  assertion result.theoretical_taxable_base = $3,000.00
```

```catala
#[test]
declaration scope Test_W8LR04_AccumulationBeforeWindow_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationBeforeWindow_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $0.00
  assertion result.theoretical_taxable_base = $1,000.00
```

```catala
#[test]
declaration scope Test_W8LR04_AccumulationAnniversary_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationAnniversary_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $3,000.00
  assertion result.theoretical_taxable_base = $4,000.00
```

```catala
#[test]
declaration scope Test_W8LR04_AccumulationInsideWindow_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationInsideWindow_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.accumulated_previous_taxable_bases equals $2,999.99
  assertion result.theoretical_taxable_base = $3,999.99
```

```catala
#[test]
declaration scope Test_W8LR04_AccumulationFractional_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceAccumulation
scope Test_W8LR04_AccumulationFractional_Oracle:
  definition result.reduced_taxable_base equals $1,001.00
  definition result.accumulated_previous_taxable_bases equals $2,999.00
  assertion result.theoretical_taxable_base = $4,000.00
```

## Liquidación · Tarifa estatal del 7,65 % en el primer tramo

Con 4.000 € teóricos, la íntegra es 306 €. En el prorrateo de 1.001 € con coeficiente 1,05, la cuota exacta de 80,405325 € deja un beneficio de 79,60 €.

```catala
#[test]
declaration scope Test_W8LR04_Zero_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Zero_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $0.00
  definition result.gross_tax equals $0.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $0.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR04_PreviousOnly_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_PreviousOnly_Oracle:
  definition result.reduced_taxable_base equals $0.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $0.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR04_Cent_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Cent_Oracle:
  definition result.reduced_taxable_base equals $0.13
  definition result.theoretical_taxable_base equals $0.13
  definition result.gross_tax equals $0.01
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $0.01
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $0.01
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.01
  assertion result.net_tax = $0.00
  assertion result.net_tax - result.tax_liability = -$0.01
```

```catala
#[test]
declaration scope Test_W8LR04_GroupI_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_GroupI_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupI
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR04_GroupII_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_GroupII_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR04_GroupIII_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_GroupIII_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.5882
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $485.99
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $485.99
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $485.99
```

```catala
#[test]
declaration scope Test_W8LR04_GroupIV_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_GroupIV_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR04_Prorated_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Prorated_Oracle:
  definition result.reduced_taxable_base equals $1,001.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $321.30
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $80.41
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $79.60
  assertion result.net_tax = $0.80
```

```catala
#[test]
declaration scope Test_W8LR04_Excess_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Excess_Oracle:
  definition result.reduced_taxable_base equals $1,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.05
  definition result.excess_reduction equals $10.30
  definition result.state_tax_liability equals $311.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $77.75
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $76.97
  assertion result.net_tax = $0.78
```

```catala
#[test]
declaration scope Test_W8LR04_StateFirst_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_StateFirst_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $1.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $301.95
  assertion result.net_tax = $3.05
```

```catala
#[test]
declaration scope Test_W8LR04_BalanceLimit_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_BalanceLimit_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $10.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $293.04
  assertion result.net_tax = $2.96
```

```catala
#[test]
declaration scope Test_W8LR04_Exhausted_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Exhausted_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $306.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00
```

## Convivencia acreditada dentro de los quince años anteriores

```catala
#[test]
declaration scope Test_W8LR04_Care9_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Care9_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 9
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR04_Care10_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Care10_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR04_Care11_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Care11_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 11
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR04_Cohabitation10_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Cohabitation10_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR04_Cohabitation14_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Cohabitation14_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 14
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $612.00
```

```catala
#[test]
declaration scope Test_W8LR04_Cohabitation15_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Cohabitation15_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR04_Care15_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_Care15_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $605.88
  assertion result.net_tax = $6.12
```

```catala
#[test]
declaration scope Test_W8LR04_OverlapRelationshipAndCohabitation_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_OverlapRelationshipAndCohabitation_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 15
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $0.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

## Artículo 37.1 · Destino en el año siguiente y crédito por insuficiencia

```catala
#[test]
declaration scope Test_W8LR04_FoundationBeforeDeadline_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationBeforeDeadline_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-29|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $100.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $203.94
  assertion result.net_tax = $2.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationAnniversary_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationAnniversary_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $100.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $203.94
  assertion result.net_tax = $2.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationLate_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationLate_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-07-01|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationUncommitted_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationUncommitted_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationCommitted_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationCommitted_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Absent
  definition result.contribution_committed_within_year equals true
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $100.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $203.94
  assertion result.net_tax = $2.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationNotRegistered_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationNotRegistered_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals false
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationNotClaimed_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationNotClaimed_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals false
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $302.94
  assertion result.net_tax = $3.06
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationAfterState_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationAfterState_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $6.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $100.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $198.00
  assertion result.net_tax = $2.00
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationExactBalance_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationExactBalance_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $1,224.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $306.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationCredit_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationCredit_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $6.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $1,600.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $300.00
  assertion result.unused_foundation_credit = $100.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationNoBalance_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationNoBalance_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 1.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $306.00
  definition result.state_deductions equals $306.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupII
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $306.00
  assertion result.foundation_deduction = $0.00
  assertion result.unused_foundation_credit = $100.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationGroupIV_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationGroupIV_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 0
  definition result.necessary_care_transfer equals false
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $100.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $0.00
  assertion result.net_tax = $512.00
```

```catala
#[test]
declaration scope Test_W8LR04_FoundationCareAndFoundation_Oracle:
  output result scope Isd_la_rioja_inheritance_credit.IsdLaRiojaInheritanceSettlement
scope Test_W8LR04_FoundationCareAndFoundation_Oracle:
  definition result.reduced_taxable_base equals $4,000.00
  definition result.theoretical_taxable_base equals $4,000.00
  definition result.gross_tax equals $306.00
  definition result.multiplier_coefficient equals 2.0
  definition result.excess_reduction equals $0.00
  definition result.state_tax_liability equals $612.00
  definition result.state_deductions equals $0.00
  definition result.relationship_group equals Isd_state_tariff_and_tax.IsdRelationshipGroup.GroupIV
  definition result.cohabitation_years equals 10
  definition result.necessary_care_transfer equals true
  definition result.foundation_contribution equals $400.00
  definition result.eligible_registered_foundation equals true
  definition result.accrual_date equals |2026-06-30|
  definition result.contribution_date equals Present content |2027-06-30|
  definition result.contribution_committed_within_year equals false
  definition result.claims_foundation_deduction equals true
  assertion result.tax_liability = $612.00
  assertion result.foundation_deduction = $100.00
  assertion result.unused_foundation_credit = $0.00
  assertion result.relationship_deduction = $506.88
  assertion result.net_tax = $5.12
```
