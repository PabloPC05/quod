> Using Bizkaia_tax_liability

# W2-BI-17 · Oracle · arts. 74, 77 y 78

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Zero:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Zero:
  definition tax.gross_tax equals $0.00
  definition tax.general_scale_gross_tax equals $0.00
  definition tax.total_deductions equals $0.00
  assertion tax.gross_tax_after_reduction = $0.00
  assertion tax.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_FirstCent:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_FirstCent:
  definition tax.gross_tax equals $0.01
  definition tax.general_scale_gross_tax equals $0.01
  definition tax.total_deductions equals $0.00
  assertion tax.gross_tax_after_reduction = $0.00
  assertion tax.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_OnlySavings:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_OnlySavings:
  definition tax.gross_tax equals $2000.00
  definition tax.general_scale_gross_tax equals $0.00
  definition tax.total_deductions equals $10.00
  assertion tax.gross_tax_after_reduction = $2000.00
  assertion tax.net_tax = $1990.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Below:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Below:
  definition tax.gross_tax equals $1714.99
  definition tax.general_scale_gross_tax equals $1614.99
  definition tax.total_deductions equals $99.99
  assertion tax.gross_tax_after_reduction = $100.00
  assertion tax.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_At:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_At:
  definition tax.gross_tax equals $1715.00
  definition tax.general_scale_gross_tax equals $1615.00
  definition tax.total_deductions equals $100.00
  assertion tax.gross_tax_after_reduction = $100.00
  assertion tax.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Above:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Above:
  definition tax.gross_tax equals $1715.01
  definition tax.general_scale_gross_tax equals $1615.01
  definition tax.total_deductions equals $100.00
  assertion tax.gross_tax_after_reduction = $100.01
  assertion tax.net_tax = $0.01
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Excess:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Excess:
  definition tax.gross_tax equals $1715.01
  definition tax.general_scale_gross_tax equals $1615.01
  definition tax.total_deductions equals $100.02
  assertion tax.gross_tax_after_reduction = $100.01
  assertion tax.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Once:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Once:
  definition tax.gross_tax equals $5200.00
  definition tax.general_scale_gross_tax equals $5000.00
  definition tax.total_deductions equals $175.43
  assertion tax.gross_tax_after_reduction = $3585.00
  assertion tax.net_tax = $3409.57
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Negative:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Negative:
  definition tax.gross_tax equals -$1.00
  definition tax.general_scale_gross_tax equals -$1.00
  definition tax.total_deductions equals $0.00
  assertion tax.gross_tax_after_reduction = $0.00
  assertion tax.net_tax = $0.00
```

```catala
#[test]
declaration scope Test_Bizkaia_W2BI17_Oracle_Mixed:
  tax scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_Bizkaia_W2BI17_Oracle_Mixed:
  definition tax.gross_tax equals $74.00
  definition tax.general_scale_gross_tax equals -$1.00
  definition tax.total_deductions equals $25.00
  assertion tax.gross_tax_after_reduction = $75.00
  assertion tax.net_tax = $50.00
```
