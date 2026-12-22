> Module Batch_bemploymentsolidarity

# F300-070

`sources/lgss_8_2015/2026/BOE-A-2015-11724.md:2617-2622`

###### Artículo 153. Cotización en supuestos de compatibilidad de jubilación y trabajo.

Durante la realización de un trabajo por cuenta ajena compatible con la pensión de jubilación, en los términos establecidos en el artículo 214, los empresarios y los trabajadores cotizarán al Régimen General únicamente por incapacidad temporal y por contingencias profesionales, según la normativa reguladora de dicho Régimen, si bien quedarán sujetos a una cotización especial de solidaridad del 9 por ciento sobre la base de cotización por contingencias comunes, no computable a efectos de prestaciones, que se distribuirá entre ellos, corriendo a cargo del empresario el 7 por ciento y del trabajador el 2 por ciento.

    > <small>Se modifica por la disposición final 38.1 de la Ley 11/2020, de 30 de diciembre. [Ref. BOE-A-2020-17339#df-39](https://www.boe.es/buscar/doc.php?id=BOE-A-2020-17339)</small>

```catala-metadata
declaration scope BatchBEmploymentSolidarity:
  input eligible_amount content money
  input conditions_met content boolean
  output amount content money

```

```catala
scope BatchBEmploymentSolidarity:
  label clause_result
  definition amount equals
    if conditions_met then ($1.00 * ((decimal of eligible_amount) * 0.09000000)) else $0
```
