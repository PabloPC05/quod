> Module Extremadura_guarantee_rate

# ExtremaduraGuaranteeRate

## CCAA_EXTREMADURA (BOE-A-2018-8159)

###### Artículo 48. Tipo de gravamen reducido para las Sociedades de Garantía Recíproca.

Se aplicará el tipo de gravamen del 0,1 % a los documentos notariales que formalicen la constitución y cancelación de derechos reales de garantía cuyo sujeto pasivo sea una Sociedad de Garantía Recíproca, que desarrolle su actividad en el ámbito de la Comunidad Autónoma de Extremadura.

## Alcance técnico

Constitución y cancelación son operaciones alternativas. taxpayer_guarantee_society identifica a la sociedad de garantía recíproca como sujeto pasivo. activity_in_extremadura es el vínculo territorial de la sociedad exigido en este artículo. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope ExtremaduraGuaranteeRate:
  input notarial_document content boolean
  input creation content boolean
  input cancellation content boolean
  input real_security_right content boolean
  input taxpayer_guarantee_society content boolean
  input activity_in_extremadura content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope ExtremaduraGuaranteeRate:
  definition applicable equals
    notarial_document
    and (creation or cancellation)
    and real_security_right
    and taxpayer_guarantee_society
    and activity_in_extremadura

  definition applicable_rate equals
    if applicable then 0.001 else 0.0
```
