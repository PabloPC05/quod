> Using Navarre_primary_residence_investment_deduction

# Tests de frontera — W2-NA-35

Los umbrales de 7.000 y 15.000 euros se prueban en `u-0.01`, `u` y `u+0.01`; también se prueba la base en cero. `negative_money` se prueba con una cantidad negativa. La parte financiada que activa los tres puntos adicionales y el límite temporal de diez períodos se comprueban en casos separados.

```catala
#[test]
declaration scope Test_W2NA35_Base_7000_U_Menos:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Base_7000_U_Menos:
  definition result.amounts_paid_in_period equals $6,999.99
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2NA35_Base_7000_U:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Base_7000_U:
  definition result.amounts_paid_in_period equals $7,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2NA35_Base_7000_U_Mas:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Base_7000_U_Mas:
  definition result.amounts_paid_in_period equals $7,000.01
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $1,050.00
```

```catala
#[test]
declaration scope Test_W2NA35_Base_15000_U_Menos:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Base_15000_U_Menos:
  definition result.amounts_paid_in_period equals $14,999.99
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $2,250.00
```

```catala
#[test]
declaration scope Test_W2NA35_Base_15000_U:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Base_15000_U:
  definition result.amounts_paid_in_period equals $15,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $2,250.00
```

```catala
#[test]
declaration scope Test_W2NA35_Base_15000_U_Mas:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Base_15000_U_Mas:
  definition result.amounts_paid_in_period equals $15,000.01
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $2,250.00
```

```catala
#[test]
declaration scope Test_W2NA35_Individual_Cero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Individual_Cero:
  definition result.amounts_paid_in_period equals $0.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA35_Conjunta_Cero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Conjunta_Cero:
  definition result.amounts_paid_in_period equals $0.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA35_Importe_Cero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Importe_Cero:
  definition result.amounts_paid_in_period equals $0.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA35_Dinero_Negativo:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Dinero_Negativo:
  definition result.amounts_paid_in_period equals -$1.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA35_Vivienda_Protegida_Periodo_9:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Vivienda_Protegida_Periodo_9:
  definition result.amounts_paid_in_period equals $1,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals true
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 9
  assertion result.primary_residence_investment_deduction = $200.00
```

```catala
#[test]
declaration scope Test_W2NA35_Vivienda_Protegida_Periodo_10:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Vivienda_Protegida_Periodo_10:
  definition result.amounts_paid_in_period equals $1,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals true
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 10
  assertion result.primary_residence_investment_deduction = $150.00
```

```catala
#[test]
declaration scope Test_W2NA35_No_Derecho_Anterior_2013:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_No_Derecho_Anterior_2013:
  definition result.amounts_paid_in_period equals $1,000.00
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals true
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA35_Limited_Rehabilitation_Rate_23:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Limited_Rehabilitation_Rate_23:
  definition result.amounts_paid_in_period equals $1,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals true
  definition result.investment_category equals Rehabilitation
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $230.00
```

```catala
#[test]
declaration scope Test_W2NA35_Limited_Accessibility_Rate_35:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_W2NA35_Limited_Accessibility_Rate_35:
  definition result.amounts_paid_in_period equals $1,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals true
  definition result.investment_category equals AccessibilityWorks
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $350.00
```
