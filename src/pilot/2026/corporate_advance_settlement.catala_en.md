> Module Corporate_advance_settlement

# CorporateAdvanceSettlement

## LIS_27_2014 (BOE-A-2014-12328)

###### Artículo 41. Deducción de las retenciones, ingresos a cuenta y pagos fraccionados.

Serán deducibles de la cuota líquida o, en su caso, de la cuota líquida mínima:

a) Las retenciones a cuenta.

b) Los ingresos a cuenta.

c) Los pagos fraccionados.

Cuando dichos conceptos superen el importe de la cuota líquida del Impuesto o, en su caso, de la cuota líquida mínima, la Administración tributaria procederá a devolver, de oficio, el exceso.

## Alcance técnico

Importes no negativos. net_charge es la cuota líquida ordinaria y minimum_charge la mínima, que la sustituye si minimum_charge_applies. Deducir retenciones, ingresos a cuenta y pagos fraccionados. Devolver saldo a ingresar y exceso a devolver de oficio en dos salidas no negativas, ambas cero si coinciden. No gestionar el pago material. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno.

```catala-metadata
declaration scope CorporateAdvanceSettlement:
  input net_charge content money
  input minimum_charge_applies content boolean
  input minimum_charge content money
  input withholding content money
  input payments_on_account content money
  input instalments content money
  output payable content money
  output refund content money
```

```catala
scope CorporateAdvanceSettlement:
  definition payable equals
    if minimum_charge_applies then
      if minimum_charge >= withholding + payments_on_account + instalments then
        minimum_charge - withholding - payments_on_account - instalments
      else
        $0.00
    else
      if net_charge >= withholding + payments_on_account + instalments then
        net_charge - withholding - payments_on_account - instalments
      else
        $0.00

  definition refund equals
    if minimum_charge_applies then
      if withholding + payments_on_account + instalments > minimum_charge then
        withholding + payments_on_account + instalments - minimum_charge
      else
        $0.00
    else
      if withholding + payments_on_account + instalments > net_charge then
        withholding + payments_on_account + instalments - net_charge
      else
        $0.00
```
