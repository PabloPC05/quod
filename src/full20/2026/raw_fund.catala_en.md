> Module Raw_fund

# R20-03

###### Artículo 18. Obligaciones frente a tercero.

Las obligaciones frente a tercero no podrán exceder en ningún caso del 5 por ciento del activo del fondo.

No se tendrán en cuenta a estos efectos los débitos contraídos en la adquisición de elementos patrimoniales en el período que transcurra hasta la liquidación total de la correspondiente operación, ni los existentes frente a los beneficiarios hasta el momento del pago de las correspondientes prestaciones.

```catala-metadata
declaration scope RawFund:
  input fund_assets content money
  input other_debt content money
  input purchase_debt content money
  input purchase_settled content boolean
  input benefit_debt content money
  input benefit_paid content boolean
  output excluded_debt content money
  output counted_debt content money
  output debt_limit content money
  output exceeded content boolean

```

```catala
scope RawFund:

  output excluded_debt content money
  output counted_debt content money
  output debt_limit content money
  output exceeded content boolean

  definition excluded_debt equals
    (if purchase_settled then 0 EUR else purchase_debt)
    + (if benefit_paid then 0 EUR else benefit_debt)

  definition counted_debt equals other_debt + purchase_debt + benefit_debt - excluded_debt

  definition debt_limit equals money of (decimal of fund_assets * 0.05)

  definition exceeded equals counted_debt > debt_limit

# El artículo no establece reglas de redondeo ni define cómo determinar los importes de las obligaciones.
```
