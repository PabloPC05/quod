> Module Raw_heritage

# R20-10

###### Artículo 631-26. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida por esta subsección queda condicionado al mantenimiento de los bienes adquiridos en el patrimonio del adquirente durante los cinco años siguientes a la muerte del causante, salvo que dentro de este plazo fallezca el adquirente o los bienes sean adquiridos a título gratuito por la Generalitat o por un ente local territorial de Cataluña.

##### Subsección décima. Reducción por la adquisición de bienes del patrimonio natural

```catala-metadata
declaration scope RawHeritage:
  input deceased_on content date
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
scope RawHeritage:

  input deceased_on content date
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

  definition deadline equals date_of_year(deceased_on, year(deceased_on) + 5)

  definition exception_applies equals
    (owner_died and death_date >= deceased_on and death_date <= deadline)
    or
    (loss_kind = 2 or loss_kind = 3 or loss_kind = 4 or loss_kind = 5)
    and loss_date >= deceased_on
    and loss_date <= deadline
    or
    loss_kind = 0
    and loss_date >= deceased_on
    and loss_date <= deadline
    and gratuitous
    and (recipient = 1 or recipient = 2)

  definition needs_review equals
    reference_date < deceased_on
    or (loss_kind <> 0 and loss_date < deceased_on)
    or (transaction_kind <> 0 and transaction_date < deceased_on)
    or (owner_died and death_date < deceased_on)
    or
    (transaction_kind = 1 and substantial_risk
      and transaction_date >= deceased_on
      and transaction_date <= deadline
      and owner_died and death_date >= deceased_on and death_date <= deadline)
    or
    (transaction_kind = 1 and substantial_risk
      and transaction_date >= deceased_on
      and transaction_date <= deadline
      and loss_kind >= 2 and loss_kind <= 5
      and loss_date >= deceased_on and loss_date <= deadline)
    or
    (transaction_kind = 2 and substantial_risk
      and transaction_date >= deceased_on
      and transaction_date <= deadline
      and owner_died and death_date >= deceased_on and death_date <= deadline)
    or
    (transaction_kind = 2 and substantial_risk
      and transaction_date >= deceased_on
      and transaction_date <= deadline
      and loss_kind >= 2 and loss_kind <= 5
      and loss_date >= deceased_on and loss_date <= deadline)

  definition pending equals
    not needs_review
    and reference_date < deadline

  definition breach equals
    not needs_review
    and not exception_applies
    and reference_date >= deceased_on
    and reference_date >= deadline
    and (
      (loss_kind = 1 and loss_date >= deceased_on and loss_date <= deadline)
      or
      ((transaction_kind = 1 or transaction_kind = 2)
        and substantial_risk
        and transaction_date >= deceased_on
        and transaction_date <= deadline)
    )

  definition maintained equals
    not needs_review
    and not breach
    and not pending

# El texto no define el cálculo de aniversario ni la fecha límite cuando el aniversario cae en un día inexistente.
# La disposición de adquisición gratuita solo constituye excepción cuando ocurre dentro del plazo; se requiere codificación de loss_kind = 0 para representarla.
# No se introduce el importe de la reducción ni se determina obligación de pago, intereses o plazo de autoliquidación.
```
