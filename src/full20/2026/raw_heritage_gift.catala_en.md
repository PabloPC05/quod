> Module Raw_heritage_gift

# R20-12

###### Artículo 632-15. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento de los bienes objeto de la donación en el patrimonio del donatario durante los cinco años siguientes a la donación, o al negocio jurídico equiparable, salvo que en este plazo fallezca el donatario o los bienes sean adquiridos a título gratuito por la Generalitat o por un ente local territorial de Cataluña.

##### Subsección sexta. Reducción por la donación de determinadas fincas rústicas de dedicación forestal

```catala-metadata
declaration scope RawHeritageGift:
  input gift_date content date
  input reference_date content date
  input owner_died content boolean
  input death_date content date
  input loss_kind content integer
  input loss_date content date
  input transaction_kind content integer
  input transaction_date content date
  input substantial_risk content boolean
  input gratuitous content boolean
  input recipient content integer
  output deadline content date
  output exception_applies content boolean
  output pending content boolean
  output breach content boolean
  output maintained content boolean
  output needs_review content boolean

```

```catala
scope RawHeritageGift:

  input gift_date content date
  input reference_date content date
  input owner_died content boolean
  input death_date content date
  input loss_kind content integer
  input loss_date content date
  input transaction_kind content integer
  input transaction_date content date
  input substantial_risk content boolean
  input gratuitous content boolean
  input recipient content integer

  output deadline content date
  output exception_applies content boolean
  output pending content boolean
  output breach content boolean
  output maintained content boolean
  output needs_review content boolean

  definition deadline equals gift_date + period of 5 years

  definition death_in_period equals owner_died and death_date >= gift_date and death_date <= deadline
  definition excused_loss equals (loss_kind = 2 or loss_kind = 3 or loss_kind = 4 or loss_kind = 5) and loss_date >= gift_date and loss_date <= deadline
  definition gratuitous_public_transfer equals gratuitous and (recipient = 1 or recipient = 2) and loss_date >= gift_date and loss_date <= deadline
  definition exception_applies equals death_in_period or excused_loss or gratuitous_public_transfer

  definition risky_transaction equals (transaction_kind = 1 or transaction_kind = 2) and substantial_risk and transaction_date >= gift_date and transaction_date <= deadline

  definition needs_review equals reference_date < gift_date
    or (loss_kind <> 0 and loss_date < gift_date)
    or (transaction_kind <> 0 and transaction_date < gift_date)
    or (death_in_period and risky_transaction and transaction_date < death_date)
    or (risky_transaction and exception_applies and transaction_date = loss_date)

  definition pending equals not needs_review and reference_date < deadline and not exception_applies
  definition breach equals not needs_review and (risky_transaction or ((loss_kind = 1) and loss_date >= gift_date and loss_date <= deadline))
  definition maintained equals not needs_review and (reference_date >= deadline or exception_applies) and not breach

  exception:
    when needs_review:
      pending equals false
      breach equals false
      maintained equals false
      exception_applies equals false

  # No material breach is inferred from transactions whose substantial-risk flag is false.
  # The referenced rules concerning other reductions and taxable recovery amounts are not specified here.
```
