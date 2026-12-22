> Module Raw_corporate

# R20-20

###### Artículo 28. Devengo del impuesto.

El impuesto se devengará el último día del período impositivo.

## TÍTULO VI. Deuda tributaria

### CAPÍTULO I. Tipo de gravamen y cuota integra

```catala-metadata
declaration scope RawCorporate:
  input period_start content date
  input financial_close content date
  input dissolved content boolean
  input dissolution_date content date
  input moved_abroad content boolean
  input move_date content date
  input legal_change content boolean
  input change_date content date
  input form_changed content boolean
  input still_subject content boolean
  input old_rate content decimal
  input new_rate content decimal
  input old_regime content integer
  input new_regime content integer
  output period_end content date
  output accrual_date content date

```

```catala
scope RawCorporate:
  input period_start content date
  input financial_close content date
  input dissolved content boolean
  input dissolution_date content date
  input moved_abroad content boolean
  input move_date content date
  input legal_change content boolean
  input change_date content date
  input form_changed content boolean
  input still_subject content boolean
  input old_rate content decimal
  input new_rate content decimal
  input old_regime content integer
  input new_regime content integer
  output period_end content date
  output accrual_date content date

  definition period_end equals
    if dissolved then dissolution_date
    else if moved_abroad then move_date
    else if legal_change and form_changed and not still_subject then change_date
    else if legal_change and (old_rate != new_rate or old_regime != new_regime) then change_date
    else financial_close

  definition accrual_date equals period_end

# The linked article 27.3 maximum period of 12 months is not independently computable from the supplied inputs.
# Article 27.2(c) refers to Article 17.5, whose effects are not formalized here.
# Article 27.2(d) transmission-income allocation and its rebuttable presumption are omitted because no relevant inputs are supplied.
```
