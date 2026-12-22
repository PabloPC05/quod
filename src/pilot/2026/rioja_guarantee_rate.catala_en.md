> Module Rioja_guarantee_rate

# RiojaGuaranteeRate

## CCAA_LA_RIOJA (BOE-A-2017-13750)

###### Artículo 51. Tipo reducido aplicable a las sociedades de garantía recíproca.

El tipo impositivo aplicable a los documentos notariales que formalicen la constitución de derechos reales de garantía cuyo sujeto pasivo sea una sociedad de garantía recíproca que tenga su domicilio fiscal en el ámbito de la Comunidad Autónoma de La Rioja será del 0,3%.

## Alcance técnico

real_security_creation identifica constitución de un derecho real de garantía, taxpayer_sgr que el sujeto pasivo es una sociedad de garantía recíproca. tax_domicile_rioja acredita domicilio fiscal en La Rioja. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope RiojaGuaranteeRate:
  input notarial_document content boolean
  input real_security_creation content boolean
  input taxpayer_sgr content boolean
  input tax_domicile_rioja content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope RiojaGuaranteeRate:
  definition applicable equals
    notarial_document
    and real_security_creation
    and taxpayer_sgr
    and tax_domicile_rioja

  definition applicable_rate equals
    if applicable then 0.003 else 0.0
```
