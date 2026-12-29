> Using Isd_asturias_inheritance_business

# W8-AS-03 · Pruebas del Coder

## IsdAsturiasInheritanceFamilyBusiness

El intérprete debe rechazar este caso por aserción al ejecutar el scope `As03RejectNegativeBusiness`.

```catala
declaration scope As03RejectNegativeBusiness:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03RejectNegativeBusiness:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals -$0.01
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
```

```catala
#[test]
declaration scope As03FamilyZero:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyZero:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $0.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03FamilyCent:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyCent:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $0.01
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03Direct:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03Direct:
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
declaration scope As03Degree3:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03Degree3:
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
declaration scope As03Degree4:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03Degree4:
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
declaration scope As03Degree5:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03Degree5:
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
declaration scope As03FamilyWithoutLocalBusiness:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyWithoutLocalBusiness:
  definition result.local_business equals false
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
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03FamilyWithoutWealthTaxExemption:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyWithoutWealthTaxExemption:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals false
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03FamilyWithoutDomicileKeptFiveYears:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyWithoutDomicileKeptFiveYears:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals false
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03FamilyWithoutNoSubstantialLoss:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyWithoutNoSubstantialLoss:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals false
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03FamilyWithoutRetentionMetFiveYears:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyWithoutRetentionMetFiveYears:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals true
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals false
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03FamilyWithoutCollateralByBlood:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03FamilyWithoutCollateralByBlood:
  definition result.local_business equals true
  definition result.wealth_tax_exemption equals true
  definition result.domicile_kept_five_years equals true
  definition result.no_substantial_loss equals true
  definition result.spouse_or_direct_relative equals false
  definition result.collateral_by_blood equals false
  definition result.collateral_degree equals 3
  definition result.retention_met_five_years equals true
  definition result.business_value equals $10,000.00
  definition result.no_descendants_or_adoptees equals false
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03SpecialFourth:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03SpecialFourth:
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
  definition result.retention_met_ten_years equals true
  assertion result.regional_business_reduction = $9,900.00
```

```catala
#[test]
declaration scope As03SpecialLapsed:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03SpecialLapsed:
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
  definition result.retention_met_ten_years equals false
  assertion result.regional_business_reduction = $0.00
```

```catala
#[test]
declaration scope As03SpecialLoss:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03SpecialLoss:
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

```catala
#[test]
declaration scope As03SpecialDomicile:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03SpecialDomicile:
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
declaration scope As03ThirdWithoutDescendants:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceFamilyBusiness

scope As03ThirdWithoutDescendants:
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

## IsdAsturiasInheritanceEmployeeBusiness

```catala
#[test]
declaration scope As03Service0:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Service0:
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
declaration scope As03Service9:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Service9:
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
declaration scope As03Service10:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Service10:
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
declaration scope As03Service11:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Service11:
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
declaration scope As03Management0:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Management0:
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
declaration scope As03Management4:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Management4:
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
declaration scope As03Management5:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Management5:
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
declaration scope As03Management6:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03Management6:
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
declaration scope As03EmployeeWithoutUnrelated:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutUnrelated:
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
declaration scope As03EmployeeWithoutCurrentServiceContract:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutCurrentServiceContract:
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
declaration scope As03EmployeeWithoutManagementDutiesProven:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutManagementDutiesProven:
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
declaration scope As03EmployeeWithoutEffectiveNonPassiveActivity:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutEffectiveNonPassiveActivity:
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
declaration scope As03EmployeeWithoutStaffRetainedFiveYears:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutStaffRetainedFiveYears:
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
declaration scope As03EmployeeWithoutRetentionMetFiveYears:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutRetentionMetFiveYears:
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

```catala
#[test]
declaration scope As03EmployeeWithoutLocalBusiness:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutLocalBusiness:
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
declaration scope As03EmployeeWithoutWealthTaxExemption:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutWealthTaxExemption:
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
declaration scope As03EmployeeWithoutDomicileKeptFiveYears:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutDomicileKeptFiveYears:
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
declaration scope As03EmployeeWithoutNoSubstantialLoss:
  output result scope Isd_asturias_inheritance_business.IsdAsturiasInheritanceEmployeeBusiness

scope As03EmployeeWithoutNoSubstantialLoss:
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
