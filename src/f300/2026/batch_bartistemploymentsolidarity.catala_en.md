> Module Batch_bartistemploymentsolidarity

# F300-071

`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2641-2648`

###### Artículo 153 ter. Cotización de las personas pensionistas de jubilación cuando realicen actividades artísticas.

Durante la realización de un trabajo por cuenta ajena regulado en el artículo 249 quater compatible con la pensión de jubilación, los empresarios estarán obligados a solicitar el alta y cotizar en el Régimen General de la Seguridad Social únicamente por contingencias profesionales, según la normativa reguladora de dicho régimen, si bien quedarán sujetos a una cotización especial de solidaridad del 9 por ciento sobre la base de cotización por contingencias comunes, no computable a efectos de prestaciones, que se distribuirá entre empresario y trabajador, quedando a cargo del empresario el 7 por ciento y del trabajador el 2 por ciento.

    > <small>Se añade, con efectos de 1 de abril de 2023, por la disposición final 4.6 del Real Decreto-ley 1/2023, de 10 de enero. [Ref. BOE-A-2023-625#df-4](https://www.boe.es/buscar/doc.php?id=BOE-A-2023-625)</small>

#### Sección 3.ª Recaudación

```catala-metadata
declaration scope BatchBArtistEmploymentSolidarity:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBArtistEmploymentSolidarity:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.09000000)) else $0
```
