> Module Asturias_guarantee_rate

# AsturiasGuaranteeRate

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 39. Tipo de gravamen aplicable a los documentos notariales de constitución y cancelación de derechos reales de garantía cuando el sujeto pasivo sea una Sociedad de Garantía Recíproca.

Se aplicará un tipo de gravamen del 0,1 por ciento en los documentos notariales que formalicen la constitución y cancelación de derechos reales de garantía, cuando el sujeto pasivo sea una Sociedad de Garantía Recíproca con domicilio social en el Principado de Asturias.

## Alcance técnico

Constitución y cancelación son operaciones alternativas. taxpayer_guarantee_society identifica a la sociedad de garantía recíproca como sujeto pasivo. registered_office_asturias es el vínculo territorial de la sociedad exigido en este artículo. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AsturiasGuaranteeRate:
  input notarial_document content boolean
  input creation content boolean
  input cancellation content boolean
  input real_security_right content boolean
  input taxpayer_guarantee_society content boolean
  input registered_office_asturias content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope AsturiasGuaranteeRate:
  definition applicable equals
    notarial_document
    and (creation or cancellation)
    and real_security_right
    and taxpayer_guarantee_society
    and registered_office_asturias

  definition applicable_rate equals
    if applicable then 0.001 else 0.0
```
