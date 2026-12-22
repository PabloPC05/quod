> Module Leon_inheritance_relief

# LeonInheritanceRelief

## CCAA_CASTILLA_Y_LEON (BOCL-h-2013-90254)

###### Artículo 17 bis. Bonificación en adquisiciones «mortis causa».

En la cuota del impuesto sobre sucesiones y donaciones derivada de adquisiciones lucrativas «mortis causa» y de cantidades percibidas por los beneficiarios de seguros sobre la vida que se acumulen al resto de los bienes y derechos que integran la porción hereditaria, se aplicará una bonificación del 99 por 100 siempre que el adquirente sea cónyuge, descendiente o adoptado, o ascendiente o adoptante del causante.

## Alcance técnico

Adquisición mortis causa o seguro de vida acumulado a la porción hereditaria. Los restantes campos indican relaciones acreditadas con el causante. Devolver el importe de la bonificación o deducción sobre la cuota imputable tax_charge. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope LeonInheritanceRelief:
  input inheritance content boolean
  input accumulated_life_insurance content boolean
  input spouse content boolean
  input descendant content boolean
  input adopted content boolean
  input ascendant content boolean
  input adopter content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope LeonInheritanceRelief:
  definition applicable equals
    (inheritance or accumulated_life_insurance) and
    (spouse or descendant or adopted or ascendant or adopter)

  definition relief equals
    if applicable then tax_charge * 0.99 else $0.00
```
