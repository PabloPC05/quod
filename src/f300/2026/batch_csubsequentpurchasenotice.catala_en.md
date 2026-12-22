> Module Batch_csubsequentpurchasenotice

# F300-106

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:1659-1668`

###### Artículo 155. Notificación.

1\. La sociedad que, por sí misma o por medio de una sociedad filial, llegue a poseer más del diez por ciento del capital de otra sociedad deberá notificárselo de inmediato, quedando mientras tanto suspendidos los derechos correspondientes a sus participaciones.

Dicha notificación habrá de repetirse para cada una de las sucesivas adquisiciones que superen el 5 por ciento del capital.

2\. Las notificaciones previstas en el apartado anterior se recogerán en las memorias explicativas de ambas sociedades.

#### Sección 5.ª Disposiciones comunes

```catala-metadata
declaration scope BatchCSubsequentPurchaseNotice:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCSubsequentPurchaseNotice:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure > 5.0000)
```
