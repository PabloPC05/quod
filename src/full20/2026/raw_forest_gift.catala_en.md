> Module Raw_forest_gift

# R20-11

###### Artículo 632-17. Regla de mantenimiento.

El disfrute definitivo de la reducción que establece esta subsección queda condicionado al mantenimiento de la finca rústica de dedicación forestal en el patrimonio del adquirente durante los diez años siguientes a la fecha de la donación o cualquier otro negocio jurídico gratuito equiparable entre vivos, salvo que el adquirente fallezca dentro de este plazo.

##### Subsección séptima. Disposiciones comunes para las reducciones que establecen las subsecciones de primera a sexta.

```catala-metadata
declaration scope RawForestGift:
  input gift_date content date
  input reference_date content date
  input owner_died content boolean
  input death_date content date
  input loss_kind content integer
  input loss_date content date
  input transaction_kind content integer
  input transaction_date content date
  input substantial_risk content boolean
  output deadline content date
  output exception_applies content boolean
  output pending content boolean
  output breach content boolean
  output maintained content boolean
  output needs_review content boolean

```

```catala
scope RawForestGift:
  input gift_date content date
  input reference_date content date
  input owner_died content boolean
  input death_date content date
  input loss_kind content integer
  input loss_date content date
  input transaction_kind content integer
  input transaction_date content date
  input substantial_risk content boolean
  output deadline content date
  output exception_applies content boolean
  output pending content boolean
  output breach content boolean
  output maintained content boolean
  output needs_review content boolean

  definition deadline equals gift_date + 10 years

  label excused_loss:
    loss_kind = 2 or loss_kind = 3 or loss_kind = 4 or loss_kind = 5

  label exception:
    owner_died and death_date <= deadline or excused_loss

  definition needs_review equals reference_date < gift_date or (loss_date < gift_date) or (transaction_date < gift_date) or (loss_kind = 1 and loss_date <= deadline and owner_died and death_date <= deadline) or (loss_kind = 1 and loss_date = death_date and owner_died and death_date <= deadline) or (transaction_kind != 0 and transaction_date <= deadline and exception)

  definition pending equals not needs_review and reference_date < deadline and not exception

  definition breach equals not needs_review and not pending and loss_kind = 1 and loss_date <= deadline

  definition exception_applies equals not needs_review and exception

  definition maintained equals not needs_review and not breach and (reference_date >= deadline or exception_applies)

# Article 632-16 sets a 95% reduction and eligibility requirements; initial entitlement is not assessed here.
# Article 632-18 extends the reductions to the stated property rights; no additional inputs permit assessing that scope.
# Article 632-19 prohibits dispositions or corporate operations potentially causing substantial value loss. Its cited recovery rule and procedure cannot be calculated from the supplied inputs.
# A transaction with substantial_risk is not treated as an established breach without further statutory facts.
```
