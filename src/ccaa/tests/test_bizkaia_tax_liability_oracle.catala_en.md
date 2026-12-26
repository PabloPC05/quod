> Using Bizkaia_tax_liability

# Tests (Oracle) — W2-BI-17 Minoración de cuota y cuota líquida de Bizkaia

Cálculos manuales del art. 77 (minoración de $1,615.00 por declaración, aplicada a la cuota general) y del art. 78.2 (cuota líquida nunca negativa), desde la Norma Foral 13/2013 fijada en `sources/ccaa/2026/bizkaia/NF-13-2013.md`.

```catala
#[test]
declaration scope Test_W2BI17_Bizkaia_Reduction_below:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_W2BI17_Bizkaia_Reduction_below:
  definition result.gross_tax equals $1,914.99
  definition result.general_scale_gross_tax equals $1,614.99
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $300.00
  assertion result.net_tax = $300.00


#[test]
declaration scope Test_W2BI17_Bizkaia_Reduction_at:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_W2BI17_Bizkaia_Reduction_at:
  definition result.gross_tax equals $1,915.00
  definition result.general_scale_gross_tax equals $1,615.00
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $300.00
  assertion result.net_tax = $300.00


#[test]
declaration scope Test_W2BI17_Bizkaia_Reduction_above:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_W2BI17_Bizkaia_Reduction_above:
  definition result.gross_tax equals $1,915.01
  definition result.general_scale_gross_tax equals $1,615.01
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $300.01
  assertion result.net_tax = $300.01


#[test]
declaration scope Test_W2BI17_Bizkaia_Net_Tax_Floor:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_W2BI17_Bizkaia_Net_Tax_Floor:
  definition result.gross_tax equals $100.00
  definition result.general_scale_gross_tax equals $100.00
  definition result.total_deductions equals $200.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.net_tax = $0.00


#[test]
declaration scope Test_W2BI17_Bizkaia_Negative_Money:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_W2BI17_Bizkaia_Negative_Money:
  definition result.gross_tax equals -$1.00
  definition result.general_scale_gross_tax equals -$1.00
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $0.00
  assertion result.net_tax = $0.00


#[test]
declaration scope Test_W2BI17_Bizkaia_Reduction_Zero:
  output result scope Bizkaia_tax_liability.BizkaiaTaxLiability

scope Test_W2BI17_Bizkaia_Reduction_Zero:
  definition result.gross_tax equals $300.00
  definition result.general_scale_gross_tax equals $0.00
  definition result.total_deductions equals $0.00
  assertion result.gross_tax_after_reduction = $300.00
  assertion result.net_tax = $300.00

```
