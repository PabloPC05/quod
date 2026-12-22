> Module Batch_bselfemployedartistsolidarity

# F300-092

`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:5729-5734`

###### Artículo 310 bis. Cotización de los perceptores de pensión de jubilación cuando realicen actividades artísticas.

Durante la realización de un trabajo por cuenta propia compatible con la pensión de jubilación, en los términos establecidos en el artículo 249 *quater,* las personas estarán obligadas a solicitar el alta y cotizar en este régimen especial únicamente por contingencias profesionales y quedarán sujetas a una cotización especial de solidaridad del 9 por ciento sobre su base de cotización por contingencias comunes, no computable a efectos de prestaciones.

    > <small>Se añade, con efectos de 1 de abril de 2023, por la disposición final 4.9 del Real Decreto-ley 1/2023, de 10 de enero. [Ref. BOE-A-2023-625#df-4](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-625)</small>

```catala-metadata
declaration scope BatchBSelfEmployedArtistSolidarity:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBSelfEmployedArtistSolidarity:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.09000000)) else $0
```
