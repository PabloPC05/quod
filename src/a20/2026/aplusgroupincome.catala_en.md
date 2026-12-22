> Module Aplusgroupincome

# AplusGroupIncome

## LIS_27_2014 (BOE-A-2014-12328)

###### Artículo 70. Cuota íntegra del grupo fiscal.

Se entenderá por cuota íntegra del grupo fiscal la cuantía resultante de aplicar el tipo de gravamen que corresponda, de acuerdo con el artículo anterior, a la base imponible del grupo fiscal.

En el supuesto de un grupo fiscal que aplique lo dispuesto en el artículo 105 de esta Ley, la cuota íntegra vendrá determinada por el resultado de aplicar el tipo de gravamen a la base imponible minorada o incrementada, según corresponda, por las cantidades derivadas del citado artículo 105.

## Contrato técnico

```catala-metadata
declaration scope AplusGroupIncome:
  input group_base content money
  input tax_rate content decimal
  input increase content money
  input decrease content money
  output gross_charge content money
```

```catala
scope AplusGroupIncome:
  definition gross_charge equals (group_base + increase - decrease) * tax_rate
```
