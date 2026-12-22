> Module Madrid_charge_adjustment

# Ajuste de cuota

## CCAA_MADRID (BOCM-m-2010-90068)

###### Artículo 37. Aplicación de los tipos de gravamen.

Cuando de la aplicación de los tipos de gravamen regulados en los artículos 32 y 33 anteriores resulte que a un incremento de la base imponible corresponde una porción de cuota superior a dicho incremento, se reducirá la cuota resultante en la cuantía del exceso.

## Alcance técnico

article_32_or_33 identifica el ámbito de los tipos regulados en esos dos artículos. base_increase y charge_increase son los incrementos de base y cuota ya calculados en euros, resulting_charge es la cuota antes del ajuste. Importes no negativos, incremento de cuota no superior a la cuota resultante. Devolver cuota ajustada en euros, conservando la cuota original fuera del ámbito. No recalcular los tipos.

```catala-metadata
declaration scope MadridChargeAdjustment:
  input article_32_or_33 content boolean
  input base_increase content money
  input charge_increase content money
  input resulting_charge content money
  output adjusted_charge content money
```

```catala
scope MadridChargeAdjustment:
  assertion base_increase >= $0.00
  assertion charge_increase >= $0.00
  assertion resulting_charge >= $0.00
  assertion charge_increase <= resulting_charge
  definition adjusted_charge equals
    if article_32_or_33 and charge_increase > base_increase
    then resulting_charge - (charge_increase - base_increase)
    else resulting_charge
```
