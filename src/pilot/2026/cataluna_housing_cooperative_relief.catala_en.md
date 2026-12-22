> Module Cataluna_housing_cooperative_relief

# CatalunaHousingCooperativeRelief

## CCAA_CATALUNA (BOE-A-2024-6951)

###### Artículo 641-12. Régimen de bonificación de las cooperativas de vivienda sin ánimo de lucro.

Se establece una bonificación del 100 % en la cuota del impuesto en la modalidad de transmisiones patrimoniales onerosas para las cooperativas de vivienda que cumplan los requisitos del artículo 144 de la Ley 12/2015, del 9 de julio, de cooperativas, para ser consideradas entidades sin ánimo de lucro.

## Alcance técnico

onerous_transfer acredita modalidad TPO, housing_cooperative identifica cooperativa de vivienda y nonprofit_under_144 que cumple los requisitos legales de entidad sin ánimo de lucro. Devolver el importe de la bonificación o deducción sobre la cuota imputable tax_charge. Los hechos de entrada están clasificados externamente. Importes en euros y tipos en tanto por uno. Devolver applicable y el importe o tipo previsto por este artículo. Si no aplica, devolver falso y cero, sin determinar otros regímenes.

```catala-metadata
declaration scope CatalunaHousingCooperativeRelief:
  input onerous_transfer content boolean
  input housing_cooperative content boolean
  input nonprofit_under_144 content boolean
  input tax_charge content money
  output applicable content boolean
  output relief content money
```

```catala
scope CatalunaHousingCooperativeRelief:
  definition applicable equals onerous_transfer and housing_cooperative and nonprofit_under_144
  definition relief equals if applicable then tax_charge else $0.00
```
