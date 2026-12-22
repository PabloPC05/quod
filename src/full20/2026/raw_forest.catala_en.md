> Module Raw_forest

# R20-09

###### Artículo 631-21. Regla de mantenimiento.

El disfrute definitivo de la reducción establecida en esta subsección queda condicionado al mantenimiento de la finca rústica de dedicación forestal en el patrimonio del adquirente durante los diez años siguientes a la fecha de la muerte del causante, salvo que el adquirente fallezca en este plazo.

##### Subsección octava. Reducción por adquisición de explotación agraria

    > <small>Se modifica por el art. 16.1 de la Ley 5/2026, de 20 de mayo. [Ref. BOE-A-2026-15679](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-15679)</small>

    > <small>Se modifica el título por el art. 16.1 del Decreto-ley 21/2025, de 14 de octubre. [Ref. BOE-A-2026-561](https://www.boe.es/buscar/doc.php?id=BOE-A-2026-561)</small>

```catala-metadata
declaration scope RawForest:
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
scope RawForest:
  definition deadline equals Date.add_round_down of deceased_on, 10 year
  definition needs_review equals reference_date < deceased_on or (owner_died and death_date < deceased_on) or (loss_kind > 0 and loss_date < deceased_on) or (transaction_kind > 0 and transaction_date < deceased_on) or ((owner_died and death_date <= reference_date and death_date <= deadline) and ((((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and loss_kind = 1) and loss_date <= death_date) or ((transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline) and transaction_date <= death_date))) or (((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and (loss_kind >= 2)) and (transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline) and transaction_date <= loss_date)
  label ordinary_exception_applies
  definition exception_applies equals (owner_died and death_date <= reference_date and death_date <= deadline) or ((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and (loss_kind >= 2))
  exception ordinary_exception_applies
  definition exception_applies under condition needs_review
  consequence equals false
  label ordinary_breach
  definition breach equals ((loss_kind > 0 and loss_date <= reference_date and loss_date <= deadline) and loss_kind = 1) or (transaction_kind > 0 and substantial_risk and transaction_date <= reference_date and transaction_date <= deadline)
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
