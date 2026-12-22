> Using Fifty_nonprofitincome

```catala
#[test]
declaration scope OracleFiftyNonprofitIncomeCase1:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase1:
  definition result.taxable_base equals $12,345.67
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $1,234.57

#[test]
declaration scope OracleFiftyNonprofitIncomeCase2:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase2:
  definition result.taxable_base equals $12,345.67
  definition result.non_exempt_business equals false
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNonprofitIncomeCase3:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase3:
  definition result.taxable_base equals $0.00
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNonprofitIncomeCase4:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase4:
  definition result.taxable_base equals $0.01
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNonprofitIncomeCase5:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase5:
  definition result.taxable_base equals $0.04
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.00

#[test]
declaration scope OracleFiftyNonprofitIncomeCase6:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase6:
  definition result.taxable_base equals $0.05
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyNonprofitIncomeCase7:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase7:
  definition result.taxable_base equals $0.06
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $0.01

#[test]
declaration scope OracleFiftyNonprofitIncomeCase8:
  result scope Fifty_nonprofitincome.FiftyNonprofitIncome

scope OracleFiftyNonprofitIncomeCase8:
  definition result.taxable_base equals $100.00
  definition result.non_exempt_business equals true
  assertion result.tax_amount = $10.00

```
