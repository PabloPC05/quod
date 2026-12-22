> Module Canarias_kinship_relief

# CanariasKinshipRelief

## CCAA_CANARIAS (BOC-j-2009-90008)

###### Artículo 24 ter. Bonificación de la cuota por parentesco.

Los sujetos pasivos incluidos en los grupos I, II y III de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, aplicarán una bonificación del 99,9 por 100 de la cuota tributaria derivada de las adquisiciones mortis causa y de cantidades percibidas por los beneficiarios de seguros sobre la vida que se acumulen al resto de bienes y derechos que integran la porción hereditaria del beneficiario.

## Alcance técnico

kinship_group es el grupo legal expresado en números enteros del 1 al 4. inheritance identifica adquisición mortis causa; accumulated_life_insurance identifica importes de seguro de vida acumulados a la porción hereditaria, como vía alternativa. Calcular el importe bonificado sobre la cuota imputable tax_charge. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CanariasKinshipRelief:
  input kinship_group content integer
  input inheritance content boolean
  input accumulated_life_insurance content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope CanariasKinshipRelief:
  definition applicable equals ((kinship_group = 1) or (kinship_group = 2) or (kinship_group = 3)) and (inheritance or accumulated_life_insurance)
  definition relief equals if applicable then tax_charge * 0.999 else $0.00
```
