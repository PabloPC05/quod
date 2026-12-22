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
  definition deadline equals Date.add_round_down of gift_date, 5 year
  definition needs_review equals reference_date < gift_date or (owner_died and death_date < gift_date) or (loss_kind > 0 and loss_date < gift_date) or (transaction_kind > 0 and transaction_date < gift_date) or ((owner_died and death_date <= reference_date and death_date <= deadline) and (((((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and loss_kind = 1) and not (gratuitous and (recipient = 1 or recipient = 2))) and loss_date <= death_date) or ((transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline) and transaction_date <= death_date))) or (((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and (loss_kind >= 2 or (loss_kind = 1 and gratuitous and (recipient = 1 or recipient = 2)))) and (transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline) and transaction_date <= loss_date)
  label ordinary_exception_applies
  definition exception_applies equals (owner_died and death_date <= reference_date and death_date <= deadline) or ((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and (loss_kind >= 2 or (loss_kind = 1 and gratuitous and (recipient = 1 or recipient = 2))))
  exception ordinary_exception_applies
  definition exception_applies under condition needs_review
  consequence equals false
  label ordinary_breach
  definition breach equals (((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and loss_kind = 1) and not (gratuitous and (recipient = 1 or recipient = 2))) or (transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline)
  exception ordinary_breach
  definition breach under condition exception_applies or needs_review
  consequence equals false
  label ordinary_pending
  definition pending equals reference_date < deadline
  exception ordinary_pending
  definition pending under condition needs_review or breach or exception_applies
  consequence equals false
  label ordinary_maintained
  definition maintained equals reference_date >= deadline or exception_applies
  exception ordinary_maintained
  definition maintained under condition needs_review or breach
  consequence equals false
```
