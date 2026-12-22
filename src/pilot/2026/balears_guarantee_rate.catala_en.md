> Module Balears_guarantee_rate

# BalearsGuaranteeRate

## CCAA_ILLES_BALEARS (BOE-A-2014-6925)

###### Artículo 16. Tipo de gravamen reducido aplicable a las escrituras notariales que documenten la constitución de préstamos y créditos hipotecarios a favor de una sociedad de garantía recíproca con domicilio fiscal en el territorio de las Illes Balears.

El tipo de gravamen aplicable a los documentos que formalicen la constitución y la cancelación de derechos reales de garantía a favor de una sociedad de garantía recíproca con domicilio social en el territorio de las Illes Balears será del 0,1 %.

## Alcance técnico

Documento notarial. security_creation y security_cancellation identifican constitución y cancelación de derechos reales de garantía. beneficiary_sgr indica beneficiaria SGR; registered_in_balears, domicilio social en las islas. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope BalearsGuaranteeRate:
  input security_creation content boolean
  input security_cancellation content boolean
  input beneficiary_sgr content boolean
  input registered_in_balears content boolean
  output applicable content boolean
  output applicable_rate content decimal
```

```catala
scope BalearsGuaranteeRate:
  definition applicable equals
    (security_creation or security_cancellation)
    and beneficiary_sgr
    and registered_in_balears

  definition applicable_rate equals
    if applicable then 0.001 else 0.0
```
