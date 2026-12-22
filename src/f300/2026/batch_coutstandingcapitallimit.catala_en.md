> Module Batch_coutstandingcapitallimit

# F300-124

`sources/lsc_1_2010/2026/BOE-A-2010-10544.md:3345-3350`

###### Artículo 299. Aumento con cargo a aportaciones dinerarias.

1\. En las sociedades anónimas, para todo aumento del capital cuyo contravalor consista en nuevas aportaciones dinerarias al patrimonio social, será requisito previo, salvo para las entidades aseguradoras, el total desembolso de las acciones anteriormente emitidas.

2\. No obstante lo establecido en el apartado anterior, podrá realizarse el aumento si existe una cantidad pendiente de desembolso que no exceda del tres por ciento del capital social.

```catala-metadata
declaration scope BatchCOutstandingCapitalLimit:
  input measure content decimal
  input conditions_met content boolean
  output meets_threshold content boolean

```

```catala
scope BatchCOutstandingCapitalLimit:
  label clause_result
  definition meets_threshold equals
    conditions_met and (measure <= 3.0000)
```
