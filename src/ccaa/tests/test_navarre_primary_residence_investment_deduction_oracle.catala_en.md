> Using Navarre_primary_residence_investment_deduction
> Using Fiscal_types

# Tests (Oracle) — W2-NA-35 deducción por inversión en vivienda habitual

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Individual_Zero_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Individual_Zero_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $0.00
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Individual_Below_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Individual_Below_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $6,999.99
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Individual_At_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Individual_At_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $7,000.00
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Individual_Above_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Individual_Above_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $7,000.01
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Joint_Zero_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Joint_Zero_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $0.00
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Joint_Below_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Joint_Below_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $14,999.99
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Joint_At_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Joint_At_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $15,000.00
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Joint_Above_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Joint_Above_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals $15,000.01
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals true
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```
```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Negative_Payment_No_Pre2013_Zero:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Negative_Payment_No_Pre2013_Zero:
  definition result.amounts_paid_in_period equals -$1.00
  definition result.acquisition_or_works_before_2013 equals false
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals false
  definition result.investment_category equals AcquisitionOrConstruction
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Oracle_Navarre_W2NA35_Limited_Rehabilitation_Rate_23:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Limited_Rehabilitation_Rate_23:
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
declaration scope Test_Oracle_Navarre_W2NA35_Limited_Accessibility_Rate_35:
  output result scope Navarre_primary_residence_investment_deduction.NavarrePrimaryResidenceInvestmentDeduction
scope Test_Oracle_Navarre_W2NA35_Limited_Accessibility_Rate_35:
  definition result.amounts_paid_in_period equals $1,000.00
  definition result.acquisition_or_works_before_2013 equals true
  definition result.joint_filing equals false
  definition result.price_limited_or_protected_housing equals true
  definition result.investment_category equals AccessibilityWorks
  definition result.periods_since_first_payment equals 0
  assertion result.primary_residence_investment_deduction = $350.00
```
