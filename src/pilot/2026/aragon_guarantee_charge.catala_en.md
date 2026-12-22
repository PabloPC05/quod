> Module Aragon_guarantee_charge

# AragonGuaranteeCharge

## CCAA_ARAGON (BOA-d-2005-90006)

###### Artículo 122-4. Tipo impositivo para las sociedades de garantía recíproca.

La cuota tributaria del subconcepto «Documentos Notariales» se obtendrá aplicando sobre la base liquidable el tipo reducido del 0,1 por 100 en las primeras copias de escrituras que documenten la constitución y modificación de derechos reales de garantía a favor de una sociedad de garantía recíproca con domicilio social en el territorio de la Comunidad Autónoma de Aragón.

## Alcance técnico

Escrituras de documentos notariales. security_creation y security_change identifican constitución y modificación de derechos reales de garantía. beneficiary_sgr indica beneficiaria SGR y registered_in_aragon domicilio social en Aragón. Calcular la cuota del artículo sobre la base indicada. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AragonGuaranteeCharge:
  input first_copy content boolean
  input deed content boolean
  input security_creation content boolean
  input security_change content boolean
  input beneficiary_sgr content boolean
  input registered_in_aragon content boolean
  input liquidable_base content money
  output applicable content boolean
  output tax_charge content money
```

```catala
scope AragonGuaranteeCharge:
  definition applicable equals
    first_copy
    and deed
    and (security_creation or security_change)
    and beneficiary_sgr
    and registered_in_aragon

  definition tax_charge equals
    if applicable then liquidable_base * 0.001 else $0.00
```
