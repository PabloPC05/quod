> Module Aplusasturiasmultiplier

# AplusAsturiasMultiplier

## CCAA_ASTURIAS (BOE-A-2015-945)

###### Artículo 22. Coeficientes del patrimonio preexistente.

1\. En el caso de adquisiciones «mortis causa», los coeficientes multiplicadores aplicables a la cuota íntegra en función de la cuantía del patrimonio preexistente serán los siguientes para el Grupo I:

|  |  |
| --- | --- |
| Patrimonio preexistente – Euros | Grupo I |
| De 0 a 402.678,11 | 0,0000 |
| De más de 402.678,11 a 2.007.380,43 | 0,0200 |
| De más de 2.007.380,43 a 4.020.770,98 | 0,0300 |
| Más de 4.020.770,98 | 0,0400 |

2\. En lo demás resultará de aplicación lo establecido en el artículo 22 de la Ley del Impuesto sobre Sucesiones y Donaciones.

#### Sección 4.ª Bonificaciones de la cuota

## Contrato técnico

```catala-metadata
declaration scope AplusAsturiasMultiplier:
  input acquisition content integer
  input kinship_group content integer
  input prior_wealth content money
  input national_multiplier content decimal
  input gross_charge content money
  output multiplier content decimal
  output tax_charge content money
```

```catala
scope AplusAsturiasMultiplier:
  definition multiplier equals
    if acquisition = 1 and kinship_group = 1 then
      if prior_wealth <= $402678.11 then 0.0000
      else if prior_wealth <= $2007380.43 then 0.0200
      else if prior_wealth <= $4020770.98 then 0.0300
      else 0.0400
    else national_multiplier

  definition tax_charge equals gross_charge * multiplier
```
