> Using Alava_gross_tax

# W2-VI-09 · Minoraciones y cuota íntegra

ADR 081 · CCAA_ALAVA 74 · CCAA_ALAVA 77

```catala
#[test]
declaration scope Test_Alava_09_Population0_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Population0_Oracle:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 0
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $185.00)
  assertion (result.gross_tax = $185.00)

#[test]
declaration scope Test_Alava_09_Population499_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Population499_Oracle:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 499
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $185.00)
  assertion (result.gross_tax = $185.00)

#[test]
declaration scope Test_Alava_09_Population500_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Population500_Oracle:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 500
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $185.00)
  assertion (result.gross_tax = $185.00)

#[test]
declaration scope Test_Alava_09_Population501_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Population501_Oracle:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 501
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $385.00)
  assertion (result.gross_tax = $385.00)

#[test]
declaration scope Test_Alava_09_NonResident_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_NonResident_Oracle:
  definition result.general_gross_tax equals $2,000.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 500
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $385.00)
  assertion (result.gross_tax = $385.00)

#[test]
declaration scope Test_Alava_09_Zero_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Zero_Oracle:
  definition result.general_gross_tax equals $0.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 0
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $0.00)

#[test]
declaration scope Test_Alava_09_Negative_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Negative_Oracle:
  definition result.general_gross_tax equals -$1.00
  definition result.savings_gross_tax equals $200.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 0
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $200.00)

#[test]
declaration scope Test_Alava_09_NoTransfer_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_NoTransfer_Oracle:
  definition result.general_gross_tax equals $1,000.00
  definition result.savings_gross_tax equals $300.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $50.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 500
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $350.00)

#[test]
declaration scope Test_Alava_09_Adjustment_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Adjustment_Oracle:
  definition result.general_gross_tax equals $2,500.00
  definition result.savings_gross_tax equals $300.00
  definition result.business_tax_reduction equals $100.00
  definition result.listed_securities_special_levy equals $90.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 400
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $685.00)
  assertion (result.gross_tax = $975.00)

#[test]
declaration scope Test_Alava_09_Floor_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Floor_Oracle:
  definition result.general_gross_tax equals $1,700.00
  definition result.savings_gross_tax equals $40.00
  definition result.business_tax_reduction equals $150.00
  definition result.listed_securities_special_levy equals $10.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 0
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $85.00)
  assertion (result.gross_tax = $0.00)

#[test]
declaration scope Test_Alava_09_Reduction1615Below_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Reduction1615Below_Oracle:
  definition result.general_gross_tax equals $1,614.99
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 450
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $0.00)

#[test]
declaration scope Test_Alava_09_Reduction1615At_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Reduction1615At_Oracle:
  definition result.general_gross_tax equals $1,615.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 450
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $0.00)

#[test]
declaration scope Test_Alava_09_Reduction1615Above_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Reduction1615Above_Oracle:
  definition result.general_gross_tax equals $1,615.01
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals false
  definition result.rural_area_population equals 450
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $0.00)
  assertion (result.gross_tax_after_reduction = $0.01)
  assertion (result.gross_tax = $0.01)

#[test]
declaration scope Test_Alava_09_Reduction1815Below_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Reduction1815Below_Oracle:
  definition result.general_gross_tax equals $1,814.99
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 450
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $0.00)

#[test]
declaration scope Test_Alava_09_Reduction1815At_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Reduction1815At_Oracle:
  definition result.general_gross_tax equals $1,815.00
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 450
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $0.00)
  assertion (result.gross_tax = $0.00)

#[test]
declaration scope Test_Alava_09_Reduction1815Above_Oracle:
  result scope Alava_gross_tax.AlavaGrossTax

scope Test_Alava_09_Reduction1815Above_Oracle:
  definition result.general_gross_tax equals $1,815.01
  definition result.savings_gross_tax equals $0.00
  definition result.business_tax_reduction equals $0.00
  definition result.listed_securities_special_levy equals $0.00
  definition result.habitual_residence_in_rural_area equals true
  definition result.rural_area_population equals 450
  assertion (result.general_tax_reduction = $1,615.00)
  assertion (result.rural_tax_reduction = $200.00)
  assertion (result.gross_tax_after_reduction = $0.01)
  assertion (result.gross_tax = $0.01)
```
