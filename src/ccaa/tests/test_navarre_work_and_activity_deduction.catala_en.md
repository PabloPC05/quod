> Using Navarre_work_and_activity_deduction
> Using Fiscal_types
> Using Fiscal_math
# Tests coder W2-NA-28

```catala
#[test]
declaration scope Test_Threshold_12500_zero:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_12500_zero:
  definition result.net_employment_income equals $0.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Threshold_12500_below:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_12500_below:
  definition result.net_employment_income equals $12,499.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Threshold_12500_at:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_12500_at:
  definition result.net_employment_income equals $12,500.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Threshold_12500_above:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_12500_above:
  definition result.net_employment_income equals $12,500.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Threshold_17500_zero:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_17500_zero:
  definition result.net_employment_income equals $0.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Threshold_17500_below:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_17500_below:
  definition result.net_employment_income equals $17,499.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Threshold_17500_at:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_17500_at:
  definition result.net_employment_income equals $17,500.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Threshold_17500_above:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_17500_above:
  definition result.net_employment_income equals $17,500.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Threshold_35000_zero:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_35000_zero:
  definition result.net_employment_income equals $0.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Threshold_35000_below:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_35000_below:
  definition result.net_employment_income equals $34,999.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Threshold_35000_at:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_35000_at:
  definition result.net_employment_income equals $35,000.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Threshold_35000_above:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_35000_above:
  definition result.net_employment_income equals $35,000.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $700.00
```

```catala
#[test]
declaration scope Test_Threshold_50000_zero:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_50000_zero:
  definition result.net_employment_income equals $0.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Threshold_50000_below:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_50000_below:
  definition result.net_employment_income equals $49,999.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Threshold_50000_at:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_50000_at:
  definition result.net_employment_income equals $50,000.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Threshold_50000_above:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_50000_above:
  definition result.net_employment_income equals $50,000.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $400.00
```

```catala
#[test]
declaration scope Test_Threshold_4000_zero:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_4000_zero:
  definition result.net_employment_income equals $0.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_Threshold_4000_below:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_4000_below:
  definition result.net_employment_income equals $3,999.99
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Threshold_4000_at:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_4000_at:
  definition result.net_employment_income equals $4,000.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_Threshold_4000_above:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_Threshold_4000_above:
  definition result.net_employment_income equals $4,000.01
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $1,400.00
```

```catala
#[test]
declaration scope Test_EmptyList:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_EmptyList:
  definition result.net_employment_income equals $10,000.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals []
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_NegativeEmploymentIncome:
  output result scope Navarre_work_and_activity_deduction.NavarreWorkDeduction
scope Test_NegativeEmploymentIncome:
  definition result.net_employment_income equals -$1.00
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.work_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA28_Incompatible_Simplified_Reduction:
  output result scope Navarre_work_and_activity_deduction.NavarreBusinessActivityDeduction
scope Test_W2NA28_Incompatible_Simplified_Reduction:
  definition result.net_business_income equals $10,000.00
  definition result.net_employment_income equals $0.00
  definition result.has_employment_income equals false
  definition result.simplified_modality_eligible_activity equals true
  definition result.special_modality_eligible_activity equals false
  definition result.deductible_expenses equals $0.00
  definition result.gross_business_income equals $10,000.00
  definition result.income_subject_to_withholding_percentage equals 1.0
  definition result.unemployment_benefits_amount equals $0.00
  definition result.income_attribution_entities_activity equals false
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.business_activity_deduction = $0.00
```

```catala
#[test]
declaration scope Test_W2NA28_Incompatible_Special_Reduction:
  output result scope Navarre_work_and_activity_deduction.NavarreBusinessActivityDeduction
scope Test_W2NA28_Incompatible_Special_Reduction:
  definition result.net_business_income equals $10,000.00
  definition result.net_employment_income equals $0.00
  definition result.has_employment_income equals false
  definition result.simplified_modality_eligible_activity equals false
  definition result.special_modality_eligible_activity equals true
  definition result.deductible_expenses equals $0.00
  definition result.gross_business_income equals $10,000.00
  definition result.income_subject_to_withholding_percentage equals 1.0
  definition result.unemployment_benefits_amount equals $0.00
  definition result.income_attribution_entities_activity equals false
  definition result.disability_level equals None
  definition result.active_worker equals false
  definition result.general_scale_brackets equals [Fiscal_math.ScaleBracket { -- bracket_floor: $0.00 -- bracket_width: Absent -- applicable_rate: 100% }]
  assertion result.business_activity_deduction = $0.00
```
