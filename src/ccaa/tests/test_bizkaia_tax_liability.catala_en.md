> Using Bizkaia_tax_liability

# Tests del Coder — W2-BI-17

```catala
#[test]
declaration scope Test_BI17_floor:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_BI17_floor:
  definition result.gross_tax equals $1,615.00
  definition result.general_scale_gross_tax equals $1,615.00
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_BI17_below_fixed_amount:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_BI17_below_fixed_amount:
  definition result.gross_tax equals $1,614.99
  definition result.general_scale_gross_tax equals $1,614.99
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_BI17_above_fixed_amount:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_BI17_above_fixed_amount:
  definition result.gross_tax equals $1,615.01
  definition result.general_scale_gross_tax equals $1,615.01
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $0.01
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_BI17_negative_deductions_do_not_raise_tax:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_BI17_negative_deductions_do_not_raise_tax:
  definition result.gross_tax equals $2,000.00
  definition result.general_scale_gross_tax equals $1,800.00
  definition result.total_deductions equals -$100.00
  assertion result.gross_tax_after_reduction = $385.00
  assertion result.net_tax = $385.00
```
