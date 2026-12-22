> Module Raw_natural

# R20-08

###### Artículo 631-28. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento del bien en el patrimonio del adquirente durante los diez años siguientes a la fecha de la muerte del causante, salvo que el adquirente fallezca en este plazo.

##### Subsección undécima. Reducción por sobreimposición decenal

```catala-metadata
declaration scope RawNatural:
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
scope RawNatural:

  definition deadline equals date of deceased_on + 10 years

  definition exception_applies equals owner_died and death_date <= deadline or loss_kind = 2 or loss_kind = 3 or loss_kind = 4 or loss_kind = 5

  definition pending equals reference_date < deadline

  definition breach equals not exception_applies and (loss_kind = 1 and loss_date <= deadline or transaction_kind = 1 and substantial_risk and transaction_date <= deadline or transaction_kind = 2 and substantial_risk and transaction_date <= deadline)

  definition maintained equals not pending and not exception_applies and not breach

  definition needs_review equals reference_date < deceased_on or loss_date < deceased_on or transaction_date < deceased_on or (breach and owner_died and death_date <= deadline) or (loss_date = transaction_date and (loss_kind = 1 or transaction_kind = 1 or transaction_kind = 2) and substantial_risk)

# Artículos 631-27 y 631-30 a 631-33 no permiten determinar otros extremos con las entradas disponibles.
# No se incorporan evaluación de la reducción, subrogación, plazo de presentación, cuota ni intereses.
# La fecha de aniversario debe ajustarse al calendario; el ajuste no puede expresarse sin una operación de fecha definida en la información proporcionada.
```
