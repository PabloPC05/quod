> Using Pf_urban_lease_withholding

# Tests de frontera — RIRPF 75.2.a), 75.3.g) y 100 (W4-PF-02)

Cada umbral `u` del texto legal se prueba en `u - 0.01`, `u` y `u + 0.01`; `$0` se prueba en `$0`
y `$0.01`. Los umbrales de este ticket son: 19 % (art. 100), `$900.00` (art. 75.3.g).2.º), 60 %
(art. 100, párrafo segundo) y `$0` (art. 75.3.g).

El tipo del 19 por ciento y su reducción del 60 por ciento en Ceuta y Melilla llegan por la entrada
`withholding_rate`, que fija W1-18 (`Withholdings.FixedWithholdings`): los casos de 60 % de abajo
le pasan la fracción ya reducida (19 % × 40 % = 7,6 %, es decir `0.076`).

## Art. 100: regla general del 19 por ciento

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_General_Rule_Nineteen_Percent:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_General_Rule_Nineteen_Percent:
  definition result.lease_consideration_excluding_vat equals $1,000.00
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $1,000.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $190.00
```

## Art. 100: un solo redondeo al céntimo

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Single_Rounding_To_Cent:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Single_Rounding_To_Cent:
  definition result.lease_consideration_excluding_vat equals $1,234.57
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $14,814.84
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $1,234.57
  assertion result.retention_required = true
  assertion result.withholding_amount = $234.57
```

## Art. 100, párrafo segundo: reducción del 60 por ciento en Ceuta y Melilla (19 % × 40 % = 7,6 %)

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Ceuta_Or_Melilla_Reduced_Rate:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Ceuta_Or_Melilla_Reduced_Rate:
  definition result.lease_consideration_excluding_vat equals $1,000.00
  definition result.withholding_rate equals 0.076
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $1,000.00
  assertion result.retention_required = true
  assertion result.withholding_amount = $76.00
```

## Art. 75.3.g).2.º: frontera inferior `$900.00 - 0.01`, la retención queda excluida

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Annual_Rent_Nine_Hundred_Minus_One_Cent:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Annual_Rent_Nine_Hundred_Minus_One_Cent:
  definition result.lease_consideration_excluding_vat equals $899.99
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $899.99
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $0
  assertion result.retention_required = false
  assertion result.withholding_amount = $0
```

## Art. 75.3.g).2.º: el umbral exacto de `$900.00` queda dentro de «no superen»

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Annual_Rent_Nine_Hundred:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Annual_Rent_Nine_Hundred:
  definition result.lease_consideration_excluding_vat equals $900.00
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $0
  assertion result.retention_required = false
  assertion result.withholding_amount = $0
```

## Art. 75.3.g).2.º: frontera superior `$900.00 + 0.01`, la retención ya se practica

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Annual_Rent_Nine_Hundred_Plus_One_Cent:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Annual_Rent_Nine_Hundred_Plus_One_Cent:
  definition result.lease_consideration_excluding_vat equals $900.01
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.01
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $900.01
  assertion result.retention_required = true
  assertion result.withholding_amount = $171.00
```

## Art. 100: frontera `$0` de la base

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Zero_Base:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Zero_Base:
  definition result.lease_consideration_excluding_vat equals $0
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $0
  assertion result.retention_required = true
  assertion result.withholding_amount = $0
```

## Art. 100: frontera `$0 + 0.01` de la base

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_One_Cent_Base:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_One_Cent_Base:
  definition result.lease_consideration_excluding_vat equals $0.01
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $0.01
  assertion result.retention_required = true
  assertion result.withholding_amount = $0
```

## Art. 75.3.g).1.º: vivienda arrendada por empresas para sus empleados

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Dwelling_Leased_By_Company:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Dwelling_Leased_By_Company:
  definition result.lease_consideration_excluding_vat equals $15,000.00
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals true
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $15,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = $0
  assertion result.retention_required = false
  assertion result.withholding_amount = $0
```

## Art. 75.3.g).3.º: cuota no cero del grupo 861 de las Tarifas del IAE

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Group_861_Non_Zero_Quota:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Group_861_Non_Zero_Quota:
  definition result.lease_consideration_excluding_vat equals $15,000.00
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $15,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals true
  assertion result.withholding_base = $0
  assertion result.retention_required = false
  assertion result.withholding_amount = $0
```

## Art. 75.3.g): los tres supuestos pueden concurrir sin conflicto

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Three_Exclusions_At_Once:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Three_Exclusions_At_Once:
  definition result.lease_consideration_excluding_vat equals $900.00
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals true
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $900.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals true
  assertion result.withholding_base = $0
  assertion result.retention_required = false
  assertion result.withholding_amount = $0
```

## Art. 100: base negativa — el signo se conserva (ADR 028 §4.1)

```catala
#[test]
declaration scope Test_Pf_urban_lease_withholding_Negative_Consideration:
  output result scope Pf_urban_lease_withholding.PfUrbanLeaseWithholding

scope Test_Pf_urban_lease_withholding_Negative_Consideration:
  definition result.lease_consideration_excluding_vat equals -$1,234.56
  definition result.withholding_rate equals 0.19
  definition result.dwelling_leased_by_company_for_its_employees equals false
  definition result.annual_rent_paid_by_tenant_to_same_landlord equals $12,000.00
  definition result.landlord_activity_under_group_861_with_non_zero_quota equals false
  assertion result.withholding_base = -$1,234.56
  assertion result.retention_required = true
  assertion result.withholding_amount = -$234.57
```
