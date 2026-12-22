> Module Andalucia_inheritance_relief

# AndaluciaInheritanceRelief

## CCAA_ANDALUCIA (BOE-A-2021-17915)

###### Artículo 39. Bonificación en adquisiciones «mortis causa».

Los contribuyentes incluidos en los Grupos I y II de los previstos en el artículo 20.2.a) de la Ley 29/1987, de 18 de diciembre, del Impuesto sobre Sucesiones y Donaciones, o en los supuestos de equiparaciones establecidos en el artículo 26, aplicarán una bonificación del 99% en la cuota tributaria derivada de adquisiciones *mortis causa,* incluidas las de los beneficiarios de pólizas de seguro de vida.

## Alcance técnico

Acumulación excluida. inheritance identifica adquisición mortis causa y life_insurance_death la adquisición por beneficiario de seguro de vida en ese supuesto. Grupos y equiparación ya acreditados. Calcular el importe de la bonificación sobre la cuota imputable. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope AndaluciaInheritanceRelief:
  input group_one content boolean
  input group_two content boolean
  input equivalent_under_26 content boolean
  input inheritance content boolean
  input life_insurance_death content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope AndaluciaInheritanceRelief:
  definition applicable equals
    (group_one or group_two or equivalent_under_26)
    and (inheritance or life_insurance_death)

  definition relief equals
    if applicable then tax_charge * 0.99 else $0.00
```
