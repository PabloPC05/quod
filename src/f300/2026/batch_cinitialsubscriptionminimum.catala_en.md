> Module Batch_cinitialsubscriptionminimum

# F300-102

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:625-630`

###### Artículo 44. Suscripción y desembolso de acciones.

1\. La suscripción de acciones, que no podrá modificar las condiciones del programa de fundación y del folleto informativo, deberá realizarse dentro del plazo fijado en el mismo, o del de su prórroga, si la hubiere, previo desembolso de un veinticinco por ciento, al menos, del importe nominal de cada una de ellas, que deberá depositarse a nombre de la sociedad en la entidad o entidades de crédito que al efecto se designen. Las aportaciones no dinerarias, en caso de haberlas, se efectuarán en la forma prevista en el programa de fundación.

2\. Los promotores, en el plazo de un mes contado desde el día en que finalizo el de suscripción, formalizarán ante notario la lista definitiva de suscriptores, mencionando expresamente el número de acciones que a cada uno corresponda, su clase y serie, de existir varias, y su valor nominal, así como la entidad o entidades de crédito donde figuren depositados a nombre de la sociedad el total de los desembolsos recibidos de los suscriptores. A tal efecto, entregarán al fedatario autorizante los justificantes de dichos extremos.

```catala-metadata
declaration scope BatchCInitialSubscriptionMinimum:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchCInitialSubscriptionMinimum:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.25000000)) else $0
```
