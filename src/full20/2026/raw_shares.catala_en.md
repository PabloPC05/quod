> Module Raw_shares

# R20-07

###### Artículo 631-14. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento de los elementos adquiridos en el patrimonio del adquirente durante los cinco años siguientes a la muerte del causante, salvo que el adquirente fallezca en este plazo.

##### Subsección quinta. Reducción por la adquisición de participaciones en entidades por parte de personas con vínculos laborales o profesionales

```catala-metadata
declaration scope RawShares:
  input deceased_on content date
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
scope RawShares:
  input deceased_on content date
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

  definition deadline equals deceased_on + 5 years

  definition exception_applies equals
    owner_died and death_date <= deadline
    or loss_kind = 2 or loss_kind = 3 or loss_kind = 4 or loss_kind = 5

  definition needs_review equals
    reference_date < deceased_on
    or (loss_kind != 0 and loss_date < deceased_on)
    or (transaction_kind != 0 and transaction_date < deceased_on)
    or (transaction_kind != 0 and transaction_date <= deadline and substantial_risk and owner_died and death_date <= deadline)
    or (loss_kind != 0 and loss_date <= deadline and owner_died and death_date <= deadline)

  definition pending equals
    not needs_review and reference_date < deadline

  definition breach equals
    not needs_review and not exception_applies and (
      (loss_kind = 1 and loss_date <= reference_date and loss_date <= deadline)
      or (transaction_kind = 1 and transaction_date <= reference_date and transaction_date <= deadline)
      or (transaction_kind = 2 and transaction_date <= reference_date and transaction_date <= deadline and substantial_risk)
    )

  definition maintained equals
    not needs_review and not pending and not breach and (
      exception_applies or reference_date >= deadline
    )

  exception needs_review:
    deadline = deceased_on + 5 years
    exception_applies = false
    pending = false
    breach = false
    maintained = false

  # No se especifica cómo resolver actos de disposición sin riesgo sustancial ni cómo identificar bienes subrogados; la remisión normativa no aporta reglas adicionales para estas salidas.
```
