> Using Navarre_tax_liability

# Tests de frontera — W2-NA-38

El art. 61 fija suelo cero para la cuota líquida; el art. 66 conserva signo en cuota diferencial. Se cubren `0`, `u-0.01`, `u` y `u+0.01` para el umbral `$0.00`, y entradas de dinero negativas.

```catala
#[test]
declaration scope Test_W2NA38_Cero:
  output result scope Navarre_tax_liability.NavarreTaxLiability

scope Test_W2NA38_Cero:
  definition result.gross_tax equals $0.00
  definition result.total_deductions equals $0.00
  definition result.double_taxation_deduction equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.installment_payments equals $0.00
  definition result.transparency_and_image_rights_deductions equals $0.00
  definition result.nonresident_tax_paid_on_residence_change equals $0.00
  assertion result.net_tax_liability = $0.00
  assertion result.differential_tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W2NA38_Negativo:
  output result scope Navarre_tax_liability.NavarreTaxLiability

scope Test_W2NA38_Negativo:
  definition result.gross_tax equals -$0.01
  definition result.total_deductions equals $0.00
  definition result.double_taxation_deduction equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.installment_payments equals $0.00
  definition result.transparency_and_image_rights_deductions equals $0.00
  definition result.nonresident_tax_paid_on_residence_change equals $0.00
  assertion result.net_tax_liability = $0.00
  assertion result.differential_tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W2NA38_Umbral:
  output result scope Navarre_tax_liability.NavarreTaxLiability

scope Test_W2NA38_Umbral:
  definition result.gross_tax equals $0.00
  definition result.total_deductions equals $0.01
  definition result.double_taxation_deduction equals $0.00
  definition result.withholdings_and_payments_on_account equals $0.00
  definition result.installment_payments equals $0.00
  definition result.transparency_and_image_rights_deductions equals $0.00
  definition result.nonresident_tax_paid_on_residence_change equals $0.00
  assertion result.net_tax_liability = $0.00
  assertion result.differential_tax_due = $0.00
```

```catala
#[test]
declaration scope Test_W2NA38_Positivo:
  output result scope Navarre_tax_liability.NavarreTaxLiability

scope Test_W2NA38_Positivo:
  definition result.gross_tax equals $0.01
  definition result.total_deductions equals -$1.00
  definition result.double_taxation_deduction equals $0.00
  definition result.withholdings_and_payments_on_account equals $1.00
  definition result.installment_payments equals $0.00
  definition result.transparency_and_image_rights_deductions equals $0.00
  definition result.nonresident_tax_paid_on_residence_change equals $0.00
  assertion result.net_tax_liability = $0.01
  assertion result.differential_tax_due = -$0.99
```
