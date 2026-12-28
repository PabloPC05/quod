> Using Alava_gross_tax

# W2-VI-09 · Minoraciones y cuota íntegra · Coder

```catala
#[test]
declaration scope Test_VI09_rural_0:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_rural_0:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $100.00
  definition result.business_tax_reduction equals $10.00
  definition result.listed_securities_special_levy equals $30.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 0
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $200.00
  assertion result.gross_tax_after_reduction = $185.00
  assertion result.gross_tax = $305.00
```

```catala
#[test]
declaration scope Test_VI09_rural_499:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_rural_499:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $100.00
  definition result.business_tax_reduction equals $10.00
  definition result.listed_securities_special_levy equals $30.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 499
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $200.00
  assertion result.gross_tax_after_reduction = $185.00
  assertion result.gross_tax = $305.00
```

```catala
#[test]
declaration scope Test_VI09_rural_500:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_rural_500:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $100.00
  definition result.business_tax_reduction equals $10.00
  definition result.listed_securities_special_levy equals $30.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 500
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $200.00
  assertion result.gross_tax_after_reduction = $185.00
  assertion result.gross_tax = $305.00
```

```catala
#[test]
declaration scope Test_VI09_rural_501:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_rural_501:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $100.00
  definition result.business_tax_reduction equals $10.00
  definition result.listed_securities_special_levy equals $30.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 501
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $0.00
  assertion result.gross_tax_after_reduction = $385.00
  assertion result.gross_tax = $505.00
```

```catala
#[test]
declaration scope Test_VI09_general_floor:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_general_floor:
  definition result.general_gross_tax equals $1,615.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 0
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $0.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.gross_tax = $0.00
```

```catala
#[test]
declaration scope Test_VI09_no_transfer:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_no_transfer:
  definition result.general_gross_tax equals $1,000.00
  definition result.savings_gross_tax equals $200.00
  definition result.business_tax_reduction equals $40.00
  definition result.listed_securities_special_levy equals $20.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 100
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $0.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.gross_tax = $180.00
```

```catala
#[test]
declaration scope Test_VI09_negative:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_negative:
  definition result.general_gross_tax equals (-$200.00)
  definition result.savings_gross_tax equals $80.00
  definition result.business_tax_reduction equals (-$50.00)
  definition result.listed_securities_special_levy equals (-$1.00)
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 0
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $0.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.gross_tax = $80.00
```

```catala
#[test]
declaration scope Test_VI09_floor:
  output result scope Alava_gross_tax.AlavaGrossTax

scope Test_VI09_floor:
  definition result.general_gross_tax equals $1,700.00
  definition result.savings_gross_tax equals $100.00
  definition result.business_tax_reduction equals $200.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 0
  assertion result.general_tax_reduction = $1,615.00
  assertion result.rural_tax_reduction = $0.00
  assertion result.gross_tax_after_reduction = ($1,700.00 - $1,615.00)
  assertion result.gross_tax = $0.00
```
