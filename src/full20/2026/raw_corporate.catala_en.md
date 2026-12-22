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
  definition period_end equals let cap_date equals (Date.add_round_down of period_start, 12 month) - 1 day in
    let close_date equals if financial_close < cap_date then financial_close else cap_date in
    let stop_0 equals if (dissolved) and dissolution_date < close_date then dissolution_date else close_date in
    let stop_1 equals if (moved_abroad) and move_date < stop_0 then move_date else stop_0 in
    let stop_2 equals if ((form_changed and not still_subject) or (legal_change and (old_rate != new_rate or old_regime != new_regime))) and change_date < stop_1 then change_date else stop_1 in
    stop_2
  definition accrual_date equals period_end
```
