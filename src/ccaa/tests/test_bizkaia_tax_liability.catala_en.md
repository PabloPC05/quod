> Using Bizkaia_tax_liability

```catala
#[test]
declaration scope Test_W2BI17_Lab_0:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_0:
  definition result.gross_tax equals $100.00
  definition result.general_scale_gross_tax equals $0.00
  definition result.total_deductions equals $100.00
  assertion result.gross_tax_after_reduction = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W2BI17_Lab_1:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_1:
  definition result.gross_tax equals $1,714.99
  definition result.general_scale_gross_tax equals $1,614.99
  definition result.total_deductions equals $100.00
  assertion result.gross_tax_after_reduction = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W2BI17_Lab_2:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_2:
  definition result.gross_tax equals $1,715.00
  definition result.general_scale_gross_tax equals $1,615.00
  definition result.total_deductions equals $100.00
  assertion result.gross_tax_after_reduction = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W2BI17_Lab_3:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_3:
  definition result.gross_tax equals $1,715.01
  definition result.general_scale_gross_tax equals $1,615.01
  definition result.total_deductions equals $100.00
  assertion result.gross_tax_after_reduction = $100.01
  assertion result.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_W2BI17_Lab_4:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_4:
  definition result.gross_tax equals $99.99
  definition result.general_scale_gross_tax equals -$0.01
  definition result.total_deductions equals $100.00
  assertion result.gross_tax_after_reduction = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W2BI17_Lab_5:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_5:
  definition result.gross_tax equals $100.01
  definition result.general_scale_gross_tax equals $0.01
  definition result.total_deductions equals $100.00
  assertion result.gross_tax_after_reduction = $100.00
  assertion result.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_W2BI17_Lab_6:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability
scope Test_W2BI17_Lab_6:
  definition result.gross_tax equals $1,716.00
  definition result.general_scale_gross_tax equals $1,616.00
  definition result.total_deductions equals $102.00
  assertion result.gross_tax_after_reduction = $101.00
  assertion result.net_tax = $0.00
```
